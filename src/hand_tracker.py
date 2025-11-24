import cv2
import mediapipe as mp

class HandTracker:
    """
    Class to handle hand tracking using MediaPipe Hands.
    Detects hand landmarks from webcam frames.
    """
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5,
            model_complexity=0  # Low complexity for better performance
        )
        self.mp_draw = mp.solutions.drawing_utils

    def get_landmarks(self, frame):
        """
        Process the frame and return hand landmarks if detected.
        Returns: MediaPipe HandLandmarks object or None
        """
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb)
        if results.multi_hand_landmarks:
            return results.multi_hand_landmarks[0]  # Return the first hand
        return None

    def draw_landmarks(self, frame, hand_landmarks):
        """
        Draw hand landmarks and connections on the frame.
        """
        self.mp_draw.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
