import numpy as np

class GestureClassifier:
    """
    Class to classify hand gestures based on landmarks.
    Supports: open_palm, fist, thumbs_up, pinch
    """
    def __init__(self):
        pass

    def classify(self, landmarks):
        """
        Classify the gesture from hand landmarks.
        landmarks: list of (x, y) tuples for each landmark
        Returns: string gesture name
        """
        if not landmarks:
            return 'none'

        # Landmark indices
        wrist = landmarks[0]
        thumb_cmc = landmarks[1]
        thumb_mcp = landmarks[2]
        thumb_ip = landmarks[3]
        thumb_tip = landmarks[4]
        index_mcp = landmarks[5]
        index_pip = landmarks[6]
        index_dip = landmarks[7]
        index_tip = landmarks[8]
        middle_mcp = landmarks[9]
        middle_pip = landmarks[10]
        middle_dip = landmarks[11]
        middle_tip = landmarks[12]
        ring_mcp = landmarks[13]
        ring_pip = landmarks[14]
        ring_dip = landmarks[15]
        ring_tip = landmarks[16]
        pinky_mcp = landmarks[17]
        pinky_pip = landmarks[18]
        pinky_dip = landmarks[19]
        pinky_tip = landmarks[20]

        # Pinch: distance between thumb and index tips
        dist_pinch = np.linalg.norm(np.array(thumb_tip) - np.array(index_tip))
        if dist_pinch < 0.03:  # Adjusted threshold
            return 'pinch'

        # Thumbs up: thumb extended up, others curled
        thumb_extended = thumb_tip[1] < thumb_mcp[1] - 0.05  # Thumb higher than mcp
        index_curled = index_tip[1] > index_pip[1] + 0.02
        middle_curled = middle_tip[1] > middle_pip[1] + 0.02
        ring_curled = ring_tip[1] > ring_pip[1] + 0.02
        pinky_curled = pinky_tip[1] > pinky_pip[1] + 0.02
        if thumb_extended and index_curled and middle_curled and ring_curled and pinky_curled:
            return 'thumbs_up'

        # Fist: all fingers curled, tips near palm
        fingers_curled = (
            index_tip[1] > index_mcp[1] + 0.05 and
            middle_tip[1] > middle_mcp[1] + 0.05 and
            ring_tip[1] > ring_mcp[1] + 0.05 and
            pinky_tip[1] > pinky_mcp[1] + 0.05
        )
        if fingers_curled:
            return 'fist'

        # Open palm: all fingers extended
        index_extended = index_tip[1] < index_pip[1] - 0.02
        middle_extended = middle_tip[1] < middle_pip[1] - 0.02
        ring_extended = ring_tip[1] < ring_pip[1] - 0.02
        pinky_extended = pinky_tip[1] < pinky_pip[1] - 0.02
        thumb_extended_open = thumb_tip[1] < thumb_ip[1] - 0.02
        if index_extended and middle_extended and ring_extended and pinky_extended and thumb_extended_open:
            return 'open_palm'

        # Default
        return 'open_palm'
