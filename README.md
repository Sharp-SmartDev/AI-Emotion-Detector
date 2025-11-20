# Emotion Detection Desktop App

A real-time desktop application that detects human emotions using facial recognition and computer vision technology.

## Features

- **Real-time Emotion Detection**: Analyzes facial expressions in real-time using your computer's camera
- **Modern GUI**: Clean and intuitive user interface built with tkinter
- **Multiple Emotion Recognition**: Detects 7 different emotions:
  - Happy 😊
  - Sad 😢
  - Angry 😠
  - Fear 😨
  - Surprise 😲
  - Disgust 🤢
  - Neutral 😐
- **Confidence Scoring**: Shows confidence percentage for each detected emotion
- **Emotion History**: Tracks and displays recent emotion detections with timestamps
- **Color-coded Emotions**: Each emotion is displayed with a unique color for easy identification
- **Camera Controls**: Start/stop camera functionality with proper resource management

## Screenshots

The app features:
- Live camera feed with emotion overlay
- Current emotion display with confidence
- Scrollable emotion history
- Control buttons for camera and history management

## Installation

### Prerequisites

- Python 3.8 or higher
- **Webcam/camera connected to your computer** (required for emotion detection)
- Windows 10/11 (tested on Windows)

### Step 1: Setup with Virtual Environment (Recommended)

```bash
# Double-click setup.bat to automatically create virtual environment and install dependencies
# OR run manually:
python -m venv venv
venv\Scripts\activate.bat
pip install -r requirements.txt
```

### Step 2: Run the Application

```bash
# Double-click run.bat to start the app
# OR run manually:
venv\Scripts\activate.bat
python main.py
```

## Usage

1. **Launch the App**: Double-click `run.bat` or run the Python command
2. **Start Camera**: Click the "Start Camera" button to begin video capture
3. **Face the Camera**: Position yourself clearly in front of the camera
4. **Real-time Detection**: The app will automatically detect and display your emotions:
   - **Happy** 😊 - Green color
   - **Sad** 😢 - Blue color  
   - **Angry** 😠 - Red color
   - **Fear** 😨 - Purple color
   - **Surprise** 😲 - Orange color
   - **Disgust** 🤢 - Teal color
   - **Neutral** 😐 - Gray color
5. **View Results**: Your current emotion and confidence level are displayed in real-time
6. **Monitor History**: Check the emotion history section to see recent detections with timestamps
7. **Stop Camera**: Click "Stop Camera" when finished

## Technical Details

### Libraries Used

- **OpenCV**: Computer vision and camera handling
- **DeepFace**: Advanced facial emotion recognition
- **TensorFlow/Keras**: Deep learning backend
- **Tkinter**: GUI framework
- **PIL/Pillow**: Image processing
- **NumPy**: Numerical computations

### Architecture

- **Multi-threaded Design**: Camera feed runs in separate thread for smooth performance
- **Real-time Processing**: Emotion detection every 2 seconds for optimal performance
- **Memory Management**: Automatic cleanup of temporary files and camera resources
- **Error Handling**: Robust error handling for camera and detection failures

## Troubleshooting

### Common Issues

1. **Camera Not Found**
   - Ensure your camera is connected and not being used by another application
   - Check camera permissions in Windows settings

2. **Installation Errors**
   - Make sure you have Python 3.8+ installed
   - Try upgrading pip: `python -m pip install --upgrade pip`
   - Install Visual C++ build tools if needed (for Windows)

3. **Slow Performance**
   - Close other applications using the camera
   - Ensure good lighting conditions
   - Check that your computer meets the minimum requirements

### Performance Tips

- Ensure good lighting for better face detection
- Position yourself clearly in the camera view
- Close unnecessary applications to free up system resources
- The app automatically adjusts detection frequency for optimal performance

## System Requirements

- **OS**: Windows 10/11
- **RAM**: 4GB minimum, 8GB recommended
- **Camera**: Any webcam or built-in camera
- **Python**: 3.8 or higher
- **Storage**: 500MB free space for dependencies

## Development

### Project Structure

```
AI-project/
├── main.py               # Main application file
├── run.bat              # Windows launcher script
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

### Customization

You can modify the app by:
- Adjusting detection frequency in `update_camera_feed()`
- Changing emotion colors in `emotion_colors` dictionary
- Modifying UI layout in `setup_ui()`
- Adding new features like emotion statistics or export functionality

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to contribute by:
- Reporting bugs
- Suggesting new features
- Improving the UI/UX
- Optimizing performance

## Support

If you encounter any issues or have questions, please:
1. Check the troubleshooting section above
2. Ensure all dependencies are properly installed
3. Verify your camera is working with other applications
4. Check that you have sufficient system resources

---

**Note**: This application uses machine learning models for emotion detection. Results may vary based on lighting conditions, camera quality, and facial expressions. The app is designed for educational and entertainment purposes.
