@echo off
echo Starting Emotion Detection App...
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo Virtual environment not found. Creating one...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo Installing dependencies...
    pip install "numpy<2.0" opencv-python Pillow
) else (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
)

echo Starting the application...
python main.py
pause
