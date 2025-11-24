# Hand Gesture Cursor Controller

A Python application that uses computer vision to control your computer mouse through hand gestures. Built with OpenCV and MediaPipe for real-time hand tracking and gesture recognition.

## Features

### Core Functionality
- **Real-time Hand Tracking**: Uses MediaPipe Hands for accurate hand landmark detection
- **Gesture Recognition**: Recognizes 4 distinct gestures:
  - Open Palm: Idle state
  - Fist: Left mouse click
  - Thumbs Up: Open default application
  - Pinch: Mouse drag
- **Cursor Control**: Maps index finger position to screen coordinates with smooth movement
- **Cross-Platform**: Works on macOS, Windows, and Linux

### Performance & Usability
- **30+ FPS**: Optimized with low model complexity
- **Smooth Movement**: Exponential moving average smoothing
- **Adjustable Sensitivity**: Real-time sensitivity adjustment
- **Visual Feedback**: Webcam overlay with landmarks, gesture status, and FPS
- **Toggle Control**: Enable/disable tracking without closing the app

## Requirements

- Python 3.11 (recommended for MediaPipe compatibility)
- Webcam
- macOS: TCC permissions for accessibility and screen recording
- Windows/Linux: Standard permissions

## Installation

### 1. Clone or Download the Project
```bash
cd /path/to/your/workspace
# Copy the project files to Hand Gesture Controller directory
```

### 2. Install Python 3.11 (if not already installed)
On macOS with Homebrew:
```bash
brew install python@3.11
```

### 3. Create Virtual Environment
```bash
python3.11 -m venv venv
```

### 4. Activate Virtual Environment
```bash
source venv/bin/activate
```

### 5. Install Dependencies
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application
```bash
source venv/bin/activate
python src/main.py
```

### Controls
- **Index Finger Movement**: Move mouse cursor
- **Fist Gesture**: Left click
- **Thumbs Up**: Open application (Notes on macOS, Notepad on Windows, Gedit on Linux)
- **Pinch Gesture** (Thumb + Index): Drag mouse
- **Open Palm**: Idle (no action)
- **Q Key**: Toggle tracking on/off
- **+ Key**: Increase cursor sensitivity
- **- Key**: Decrease cursor sensitivity
- **ESC Key**: Exit application

### macOS Permissions Setup
1. Go to **System Settings > Privacy & Security > Accessibility**
2. Add and enable your Python executable (usually `/opt/homebrew/bin/python3.11`)
3. Go to **System Settings > Privacy & Security > Screen Recording**
4. Add and enable the same Python executable

## Project Structure

```
Hand Gesture Controller/
├── README.md              # This file
├── requirements.txt       # Python dependencies
└── src/
    ├── main.py           # Main application entry point
    ├── hand_tracker.py   # Hand detection and landmark extraction
    ├── gesture_classifier.py  # Gesture recognition logic
    ├── cursor_controller.py   # Mouse control interface
    └── utils.py          # Utility functions (smoothing)
```

## How It Works

### Hand Tracking
1. Captures webcam feed using OpenCV
2. Processes frames with MediaPipe Hands to detect 21 hand landmarks
3. Tracks index finger tip (landmark 8) for cursor positioning

### Coordinate Mapping
- Maps normalized hand coordinates (0-1) to screen coordinates
- Applies exponential smoothing for fluid movement
- Clips coordinates to screen boundaries

### Gesture Classification
Uses landmark positions to classify gestures:
- **Pinch**: Distance between thumb and index tips < threshold
- **Thumbs Up**: Thumb extended upward, other fingers curled
- **Fist**: All fingers curled toward palm
- **Open Palm**: All fingers extended

### Mouse Control
- Uses PyAutoGUI for cross-platform mouse control
- Includes error handling for permission issues
- Supports click, drag, and position operations

## Troubleshooting

### Camera Not Detected
- Try different camera indices (0, 1, 2...)
- Check camera permissions
- Ensure no other applications are using the camera

### Mouse Control Not Working (macOS)
- Verify TCC permissions are granted
- Restart the application after granting permissions
- Check System Settings for accessibility approval

### Low FPS
- Ensure good lighting
- Reduce background clutter
- Close other resource-intensive applications

### Gesture Not Recognized
- Ensure hand is clearly visible in frame
- Maintain consistent distance from camera
- Check lighting conditions

### Permission Errors
- Run with proper permissions
- On macOS, add Python to accessibility settings
- On Linux/Windows, ensure user has input device access

## Customization

### Adjusting Sensitivity
Modify the `sensitivity` variable in `main.py`:
```python
sensitivity = 1.0  # Default value
```

### Changing Gestures
Edit `gesture_classifier.py` to modify gesture detection logic.

### Adding New Gestures
1. Add gesture name to classification logic
2. Update main.py to handle the new gesture
3. Test thoroughly

## Technical Details

- **Framework**: OpenCV + MediaPipe
- **Smoothing**: Exponential moving average (α=0.2)
- **Model Complexity**: 0 (fastest)
- **Detection Confidence**: 0.5
- **Tracking Confidence**: 0.5
- **Target FPS**: 30+

## License

This project is open-source. Feel free to modify and distribute.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support

If you encounter issues:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure proper permissions are set
4. Test with different lighting/camera conditions

Enjoy controlling your computer with hand gestures!
