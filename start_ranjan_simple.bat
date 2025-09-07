@echo off
echo ============================================
echo    🤖 Ranjan AI Assistant - Simple Launcher
echo ============================================
echo.

REM Check Python installation
echo [1/3] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Please install Python 3.7+ from https://python.org
    pause
    exit /b 1
)
echo ✅ Python found

REM Install required packages
echo [2/3] Installing packages...
echo Installing core packages...
pip install SpeechRecognition==3.14.3 pyttsx3==2.99 psutil keyboard mouse Pillow opencv-python typing-extensions standard-aifc audioop-lts >nul 2>&1

echo Testing installation...
python -c "import speech_recognition, pyttsx3, psutil; print('✅ Core packages installed')" 2>nul || (
    echo ❌ Package installation failed
    echo Trying alternative installation...
    pip install --user SpeechRecognition pyttsx3 psutil keyboard mouse Pillow opencv-python
)

REM Start the application
echo [3/3] Starting Ranjan...
echo.
echo Choose mode:
echo   [G] GUI Mode (press Enter)
echo   [C] Console Mode 
echo   [T] Test Mode
set /p choice=Your choice: 

if /i "%choice%"=="C" (
    python main.py --console
) else if /i "%choice%"=="T" (
    python test_runner.py --basic
) else (
    python main.py
)

echo.
pause