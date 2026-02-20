"""
Hand tracking input module.

Responsibilities:
- Capture webcam frames
- Detect up to 2 hands
- Select one active hand
- Output normalized aim position + shoot gesture
"""

# TODO: imports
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

        # TODO: open webcam
        self.cap = cv2.VideoCapture(self.camera_index)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open webcam")

        # TODO: initialize MediaPipe Hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7,
        )

        # TODO: initialize drawing utils (optional, Phase 1 debug)
        self.mp_draw = mp.solutions.drawing_utils

    def _select_active_hand(self, hands_landmarks):
        """
        Select one hand from detected hands.
        Current rule:
        - first detected hand
        """
        # TODO: implement selection logic
        if not (hands_landmarks):
            return None

        selected_hand = hands_landmarks[0]
        return selected_hand

    def _is_shooting(self, index_tip, thumb_tip) -> bool:
        """
        Detect pinch gesture.
        """
        # TODO: compute euclidean distance
        dist_x = index_tip.x - thumb_tip.x
        dist_y = index_tip.y - thumb_tip.y
        dist = math.sqrt(dist_x**2 + dist_y**2)

        # TODO: compare with threshold
        if dist < const.PINCH_THRESHOLD:
            return True

        return False

        # return True / False

    def get_input(self):
        ret, frame = self.cap.read()
        if not ret:
            return None

        # 1. Flip early so visuals and coordinates match
        frame = cv2.flip(frame, 1)

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.hands.process(rgb_frame)

        if not result.multi_hand_landmarks:
            cv2.imshow("Raw Camera Feed", frame)  # Still show feed even if no hands
            return None

        active_hand = self._select_active_hand(result.multi_hand_landmarks)
        index_tip = active_hand.landmark[8]
        thumb_tip = active_hand.landmark[4]

        # 2. Extract coordinates
        h, w, _ = frame.shape
        x_i, y_i = int(index_tip.x * w), int(index_tip.y * h)
        x_t, y_t = int(thumb_tip.x * w), int(thumb_tip.y * h)

        # 3. Draw Debugging Visuals
        self.mp_draw.draw_landmarks(frame, active_hand, self.mp_hands.HAND_CONNECTIONS)
        cv2.circle(frame, (x_i, y_i), 8, (0, 255, 0), -1)
        cv2.circle(frame, (x_t, y_t), 8, (255, 0, 0), -1)  # Different color for thumb

        # 4. Shooting logic
        shoot = self._is_shooting(index_tip, thumb_tip)
        color = (0, 0, 255) if shoot else (0, 255, 0)  # Red if shooting

        cv2.putText(
            frame, f"SHOOT: {shoot}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2
        )

        cv2.imshow("Raw Camera Feed", frame)

        return {
            "aim": (index_tip.x, index_tip.y),
            "shoot": shoot,
        }

    def release(self):
        """
        Cleanup resources.
        """
        # TODO: release camera
        self.cap.release()
        # TODO: destroy OpenCV windows
        cv2.destroyAllWindows()
        pass
