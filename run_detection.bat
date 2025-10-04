@echo off
REM Batch script to run shark detection on Windows

echo === Shark & Predatory Fish Detection ===
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Install requirements if needed
if not exist ".venv\pyvenv.cfg" (
    echo Installing requirements...
    pip install -r requirements.txt
)

REM Run detection based on arguments
if "%1"=="" (
    echo Starting webcam detection...
    python src\detect_fish.py --source 0
) else if "%1"=="camera" (
    echo Starting camera detection...
    python src\detect_fish.py --source 0 %2 %3 %4 %5
) else if "%1"=="video" (
    if "%2"=="" (
        echo Error: Please specify video file path
        echo Usage: run_detection.bat video "path\to\video.mp4"
        pause
        exit /b 1
    )
    echo Processing video: %2
    python src\detect_fish.py --source %2 %3 %4 %5 %6
) else if "%1"=="examples" (
    echo Running examples...
    python examples.py
) else if "%1"=="help" (
    echo Usage:
    echo   run_detection.bat                    - Start webcam detection
    echo   run_detection.bat camera            - Start camera detection
    echo   run_detection.bat video "file.mp4"  - Process video file
    echo   run_detection.bat examples          - Run example scripts
    echo   run_detection.bat help              - Show this help
    echo.
    echo Additional options can be passed after the main command:
    echo   --save                 - Save output video
    echo   --conf 0.6            - Set confidence threshold
    echo   --no-display          - Run without display
    pause
) else (
    echo Processing source: %1
    python src\detect_fish.py --source %1 %2 %3 %4 %5
)

echo.
echo Detection completed.
pause