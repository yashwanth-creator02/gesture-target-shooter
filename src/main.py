import cv2

from input.hand_tracker import HandTracker


def main():
    tracker = HandTracker()
    try:
        while True:
            input_state = tracker.get_input()

            if input_state:
                print(input_state)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                print("Exiting...")
                break

    except KeyboardInterrupt:
        print("\nStopped by user...")
    finally:
        tracker.release()


if __name__ == "__main__":
    main()
