import pyautogui

class CursorController:
    """
    Class to control the mouse cursor using pyautogui.
    """
    def __init__(self):
        pyautogui.FAILSAFE = False  # Disable failsafe
        pyautogui.PAUSE = 0  # No pause between actions

    def move_to(self, x, y):
        """
        Move cursor to (x, y)
        """
        try:
            pyautogui.moveTo(int(x), int(y))
        except Exception as e:
            print(f"Failed to move cursor: {e}")

    def click(self):
        """
        Perform left click
        """
        try:
            pyautogui.click()
        except Exception as e:
            print(f"Failed to click: {e}")

    def double_click(self):
        """
        Perform double click
        """
        pyautogui.doubleClick()

    def drag(self, x, y):
        """
        Drag to (x, y) - assumes mouse is already down
        """
        try:
            pyautogui.dragTo(int(x), int(y), duration=0.1)
        except Exception as e:
            print(f"Failed to drag: {e}")
