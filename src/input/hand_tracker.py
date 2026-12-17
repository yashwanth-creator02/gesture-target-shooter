"""
Hand tracking input module.

Responsibilities:
- Capture webcam frames
- Detect up to 2 hands
- Select one active hand
- Output normalized aim position + shoot gesture
"""

import math

import cv2
import mediapipe as mp

import utils.constants as const


class HandTracker:
    def __init__(self, camera_index: int = 0):
        """
        Initialize camera and MediaPipe.
        """
        self.camera_index = camera_index

        # Establish connection to the system's default webcam
        self.cap = cv2.VideoCapture(self.camera_index)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open webcam")

        # Initialize MediaPipe Hands solution with specific tracking sensitivities
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,  # Set to False to treat input as a video stream
            max_num_hands=2,  # Allows tracking of both hands if present
            min_detection_confidence=0.7,  # Threshold for initial hand detection
            min_tracking_confidence=0.7,  # Threshold for tracking landmarks frame-to-frame
        )

        # Initialize MediaPipe drawing utilities for debug visualization
        self.mp_draw = mp.solutions.drawing_utils

    def _select_active_hand(self, hands_landmarks):
        """
        Select one hand from detected hands.
        Current rule:
        - first detected hand
        """
        # Ensure at least one hand is detected before selecting
        if not (hands_landmarks):
            return None

        # Return the landmarks of the primary detected hand
        selected_hand = hands_landmarks[0]
        return selected_hand

    def _is_shooting(self, index_tip, thumb_tip, aspect=1.0) -> bool:
        """
        Detect pinch gesture.
        """
        # Scale x by the frame aspect ratio so normalized coords form a real circle
        dist_x = (index_tip.x - thumb_tip.x) * aspect
        dist_y = index_tip.y - thumb_tip.y
        dist = math.hypot(dist_x, dist_y)
        return dist < const.PINCH_THRESHOLD

    def get_input(self):
        """
        Process the current frame and return normalized hand tracking data.
        """
        ret, frame = self.cap.read()
        if not ret:
            return None

        # 1. Flip early so visuals and coordinates match (Mirror effect)
        frame = cv2.flip(frame, 1)

        # MediaPipe requires RGB images, while OpenCV captures in BGR
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.hands.process(rgb_frame)

        h, w, _ = frame.shape
        input_state = None

        if result.multi_hand_landmarks:
            # Focus on a single hand to determine aim and shooting state
            active_hand = self._select_active_hand(result.multi_hand_landmarks)
            # Landmark 8 is the Index Finger Tip, Landmark 4 is the Thumb Tip
            index_tip = active_hand.landmark[8]
            thumb_tip = active_hand.landmark[4]

            # 2. Extract pixel coordinates for drawing (denormalizing MediaPipe 0.0-1.0 values)
            x_i, y_i = int(index_tip.x * w), int(index_tip.y * h)
            x_t, y_t = int(thumb_tip.x * w), int(thumb_tip.y * h)

            # 3. Draw Debugging Visuals
            # Draw the hand skeleton and circle indicators for the tracked tips
            self.mp_draw.draw_landmarks(frame, active_hand, self.mp_hands.HAND_CONNECTIONS)
            cv2.circle(frame, (x_i, y_i), 8, (0, 255, 0), -1)  # Green for index
            cv2.circle(frame, (x_t, y_t), 8, (255, 0, 0), -1)  # Blue for thumb

            # 4. Shooting logic
            shoot = self._is_shooting(index_tip, thumb_tip, w / h)
            color = (
                (0, 0, 255) if shoot else (0, 255, 0)
            )  # Switch to Red when pinch is detected

            # Overlay text status on the camera feed
            cv2.putText(
                frame,
                f"SHOOT: {shoot}",
                (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                color,
                2,
            )

            # Aim with the index finger tip: it stays steady while the thumb closes
            input_state = {
                "aim": (index_tip.x, index_tip.y),
                "shoot": shoot,
            }

        # Display the debug window if enabled in the project constants
        if const.ENABLE_DEBUG_CAM:
            cv2.imshow("Raw Camera Feed", frame)
            cv2.waitKey(1)

        return input_state

    def release(self):
        """
        Cleanup resources.
        """
        # Release the webcam hardware back to the OS
        self.cap.release()
        # Ensure any open OpenCV preview windows are closed
        cv2.destroyAllWindows()
