@echo off
echo ============================================
echo    🤖 Ranjan AI Assistant Launcher
echo ============================================
echo.

REM Check if Python is installed
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed or not in PATH
    echo Please install Python 3.7 or higher from https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✅ Python %PYTHON_VERSION% found

REM Check if we're already in a virtual environment
if defined VIRTUAL_ENV (
    echo ✅ Already in virtual environment: %VIRTUAL_ENV%
    goto install_packages
)

REM Check if virtual environment exists
echo [2/5] Setting up virtual environment...
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Error: Failed to create virtual environment
        echo This might be due to permissions or Python installation issues
        pause
        exit /b 1
    )
    echo ✅ Virtual environment created
) else (
    echo ✅ Virtual environment already exists
)

REM Activate virtual environment
echo [3/5] Activating virtual environment...
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
    echo ✅ Virtual environment activated
) else (
    echo ❌ Error: Virtual environment activation script not found
    echo Try deleting the 'venv' folder and run this script again
    pause
    exit /b 1
)

:install_packages
REM Install requirements
echo [4/5] Installing/updating required packages...
echo This may take a few minutes on first run...
python -m pip install --upgrade pip >nul 2>&1

REM Install packages one by one for better error handling
echo Installing SpeechRecognition...
pip install SpeechRecognition==3.14.3
if errorlevel 1 (
    echo ❌ Warning: Failed to install SpeechRecognition
)

echo Installing pyttsx3...
pip install pyttsx3==2.99
if errorlevel 1 (
    echo ❌ Warning: Failed to install pyttsx3
)

echo Installing Python 3.13 compatibility packages...
pip install typing-extensions standard-aifc audioop-lts
if errorlevel 1 (
    echo ❌ Warning: Failed to install compatibility packages
)

echo Installing system packages...
pip install psutil pygetwindow opencv-python Pillow keyboard mouse
if errorlevel 1 (
    echo ❌ Warning: Some system packages failed to install
)

REM Try to install pyaudio (often problematic)
echo Installing PyAudio (this might fail - it's optional)...
pip install pyaudio >nul 2>&1
if errorlevel 1 (
    echo ⚠️ PyAudio installation failed (this is common and OK)
    echo Voice recognition will still work with default audio
)

echo ✅ Package installation completed

REM Verify critical imports
echo [5/5] Verifying installation...
python -c "import speech_recognition; print('✅ SpeechRecognition OK')" 2>nul || echo "❌ SpeechRecognition import failed"
python -c "import pyttsx3; print('✅ pyttsx3 OK')" 2>nul || echo "❌ pyttsx3 import failed"
python -c "import psutil; print('✅ psutil OK')" 2>nul || echo "❌ psutil import failed"

echo.
echo ============================================
echo    🚀 Starting Ranjan AI Assistant
echo ============================================
echo.
echo You can choose:
echo   [G] GUI Mode (default) - Graphical interface
echo   [C] Console Mode - Command line interface
echo   [T] Test Mode - Run basic tests first
echo.
set /p choice=Enter your choice (G/C/T) or press Enter for GUI: 

if /i "%choice%"=="C" (
    echo Starting in Console Mode...
    python main.py --console
) else if /i "%choice%"=="T" (
    echo Running basic tests...
    python test_runner.py --basic
    if errorlevel 1 (
        echo.
        echo ❌ Tests failed. Check the output above for issues.
        pause
        exit /b 1
    )
    echo.
    echo ✅ Tests passed! Starting GUI mode...
    python main.py
) else (
    echo Starting in GUI Mode...
    python main.py
)

if errorlevel 1 (
    echo.
    echo ❌ Ranjan AI Assistant encountered an error.
    echo Check the error messages above for details.
    echo You can try running 'python test_runner.py --basic' to diagnose issues.
)

echo.
echo Thank you for using Ranjan AI Assistant!
pause