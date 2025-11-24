import cv2
import time
import platform
import subpr    # Settings
    sensitivity = 1.0  # Adjustable cursor speed
    enabled = True
    dragging = False
    last_open = 0
    open_cooldown = 2  # seconds
    prev_time = time.time()
    fps = 0

    # Get screen size
    screen_width, screen_height = pyautogui.size()

    print("Hand Gesture Cursor Controller started.")
    print("Controls:")
    print("- Move index finger to move cursor")
    print("- Fist: Left click")
    print("- Thumbs up: Open app")
    print("- Pinch: Drag")
    print("- Press 'q' to toggle tracking on/off")
    print("- Press '+' to increase sensitivity, '-' to decrease")
    print("- Press ESC to exit")
    print("Note: On macOS, ensure TCC permissions for screen control and accessibility are granted.")gui
import numpy as np
from hand_tracker import HandTracker
from gesture_classifier import GestureClassifier
from cursor_controller import CursorController
from utils import ExponentialMovingAverage

def open_app():
    """
    Open a default application based on OS.
    macOS: Notes.app
    Windows: notepad.exe
    Linux: gedit
    """
    os_name = platform.system()
    try:
        if os_name == 'Darwin':  # macOS
            subprocess.run(['open', '/System/Applications/Notes.app'])
        elif os_name == 'Windows':
            subprocess.run(['notepad.exe'])
        elif os_name == 'Linux':
            subprocess.run(['gedit'])
        print(f"Opened app on {os_name}")
    except Exception as e:
        print(f"Failed to open app: {e}")

def main():
    """
    Main function to run the Hand Gesture Cursor Controller.
    """
    # Try to open camera
    cap = None
    for i in range(3):  # Try indices 0,1,2
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            print(f"Camera opened at index {i}")
            break
    else:
        print("No camera detected. Please check your camera connection.")
        return

    # Initialize components
    hand_tracker = HandTracker()
    gesture_classifier = GestureClassifier()
    cursor_controller = CursorController()
    smoothing = ExponentialMovingAverage(alpha=0.2)

    # Settings
    sensitivity = 1.0  # Adjustable cursor speed
    enabled = True
    dragging = False
    last_open = 0
    open_cooldown = 2  # seconds
    prev_time = time.time()
    fps = 0

    # Get screen size
    screen_width, screen_height = pyautogui.size()

    print("Hand Gesture Cursor Controller started.")
    print("Controls:")
    print("- Move index finger to move cursor")
    print("- Fist: Left click")
    print("- Thumbs up: Open app")
    print("- Pinch: Drag")
    print("- Press 'q' to toggle tracking on/off")
    print("- Press '+' to increase sensitivity, '-' to decrease")
    print("- Press ESC to exit")
    print("Note: On macOS, ensure TCC permissions for screen control and accessibility are granted.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to read frame")
            break

        frame = cv2.flip(frame, 1)  # Mirror for natural movement
        cam_h, cam_w = frame.shape[:2]

        # Get hand landmarks
        hand_landmarks = hand_tracker.get_landmarks(frame)

        if hand_landmarks:
            # Extract landmarks as list of (x, y)
            landmarks = [(lm.x, lm.y) for lm in hand_landmarks.landmark]

            # Index finger tip (landmark 8)
            index_tip = landmarks[8]

            # Map to screen coordinates
            screen_x = np.interp(index_tip[0] * cam_w, [0, cam_w], [0, screen_width])
            screen_y = np.interp(index_tip[1] * cam_h, [0, cam_h], [0, screen_height])

            # Smooth the movement
            smoothed_x, smoothed_y = smoothing.update(screen_x, screen_y)

            # Clip to screen bounds
            smoothed_x = np.clip(smoothed_x, 0, screen_width)
            smoothed_y = np.clip(smoothed_y, 0, screen_height)

            # Classify gesture
            gesture = gesture_classifier.classify(landmarks)

            # Draw landmarks
            hand_tracker.draw_landmarks(frame, hand_landmarks)

            # UI Text
            cv2.putText(frame, f'Gesture: {gesture.upper()}', (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
            cv2.putText(frame, f'Cursor: ({int(smoothed_x)}, {int(smoothed_y)})', (10, 60),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
            cv2.putText(frame, f'Tracking: {"ON" if enabled else "OFF"}', (10, 90),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            cv2.putText(frame, f'FPS: {fps:.1f}', (10, 120),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
            cv2.putText(frame, f'Sensitivity: {sensitivity:.1f}', (10, 150),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

            if enabled:
                # Apply sensitivity
                move_x = smoothed_x * sensitivity
                move_y = smoothed_y * sensitivity

                # Clip again after sensitivity
                move_x = np.clip(move_x, 0, screen_width)
                move_y = np.clip(move_y, 0, screen_height)

                # Move cursor
                cursor_controller.move_to(move_x, move_y)

                # Handle gestures
                if gesture == 'fist':
                    cursor_controller.click()
                    time.sleep(0.2)  # Prevent rapid clicks
                elif gesture == 'thumbs_up':
                    if time.time() - last_open > open_cooldown:
                        open_app()
                        last_open = time.time()
                elif gesture == 'pinch':
                    if not dragging:
                        try:
                            pyautogui.mouseDown()
                            dragging = True
                        except Exception as e:
                            print(f"Failed to start drag: {e}")
                    # Continue moving while dragging
                else:  # open_palm or others
                    if dragging:
                        try:
                            pyautogui.mouseUp()
                            dragging = False
                        except Exception as e:
                            print(f"Failed to stop drag: {e}")
        else:
            cv2.putText(frame, 'No hand detected', (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        cv2.imshow('Hand Gesture Cursor Controller', frame)

        # Calculate FPS
        curr_time = time.time()
        fps = 1 / (curr_time - prev_time) if curr_time - prev_time > 0 else 0
        prev_time = curr_time

        # Check for key presses
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            enabled = not enabled
            print(f"Tracking {'enabled' if enabled else 'disabled'}")
        elif key == ord('+'):
            sensitivity = min(3.0, sensitivity + 0.1)
            print(f"Sensitivity increased to {sensitivity:.1f}")
        elif key == ord('-'):
            sensitivity = max(0.1, sensitivity - 0.1)
            print(f"Sensitivity decreased to {sensitivity:.1f}")
        elif key == 27:  # ESC
            break

    # Cleanup
    if dragging:
        try:
            pyautogui.mouseUp()
        except Exception as e:
            print(f"Failed to release mouse: {e}")
    cap.release()
    cv2.destroyAllWindows()
    print("Application closed.")

if __name__ == '__main__':
    main()
