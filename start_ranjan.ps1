# Ranjan AI Assistant PowerShell Launcher
# For Windows PowerShell users

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "    🤖 Ranjan AI Assistant Launcher" -ForegroundColor Cyan  
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "[1/5] Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ $pythonVersion found" -ForegroundColor Green
    } else {
        throw "Python not found"
    }
} catch {
    Write-Host "❌ Error: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.7 or higher from https://python.org" -ForegroundColor Yellow
    Write-Host "Make sure to check 'Add Python to PATH' during installation" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if we're already in a virtual environment
if ($env:VIRTUAL_ENV) {
    Write-Host "✅ Already in virtual environment: $env:VIRTUAL_ENV" -ForegroundColor Green
} else {
    # Setup virtual environment
    Write-Host "[2/5] Setting up virtual environment..." -ForegroundColor Yellow
    if (!(Test-Path "venv")) {
        Write-Host "Creating virtual environment..." -ForegroundColor White
        python -m venv venv
        if ($LASTEXITCODE -ne 0) {
            Write-Host "❌ Error: Failed to create virtual environment" -ForegroundColor Red
            Read-Host "Press Enter to exit"
            exit 1
        }
        Write-Host "✅ Virtual environment created" -ForegroundColor Green
    } else {
        Write-Host "✅ Virtual environment already exists" -ForegroundColor Green
    }

    # Activate virtual environment
    Write-Host "[3/5] Activating virtual environment..." -ForegroundColor Yellow
    if (Test-Path "venv\Scripts\Activate.ps1") {
        & "venv\Scripts\Activate.ps1"
        Write-Host "✅ Virtual environment activated" -ForegroundColor Green
    } else {
        Write-Host "❌ Error: Virtual environment activation script not found" -ForegroundColor Red
        Write-Host "Try deleting the 'venv' folder and run this script again" -ForegroundColor Yellow
        Read-Host "Press Enter to exit"
        exit 1
    }
}

# Install packages
Write-Host "[4/5] Installing/updating required packages..." -ForegroundColor Yellow
Write-Host "This may take a few minutes on first run..." -ForegroundColor White

# Upgrade pip
python -m pip install --upgrade pip *>$null

# Install packages
$packages = @(
    "SpeechRecognition==3.10.0",
    "pyttsx3==2.90", 
    "psutil",
    "pygetwindow",
    "opencv-python",
    "Pillow",
    "keyboard",
    "mouse"
)

foreach ($package in $packages) {
    Write-Host "Installing $package..." -ForegroundColor White
    pip install $package *>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "⚠️ Warning: Failed to install $package" -ForegroundColor Yellow
    }
}

# Try to install pyaudio (optional)
Write-Host "Installing PyAudio (optional)..." -ForegroundColor White
pip install pyaudio *>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "⚠️ PyAudio installation failed (this is common and OK)" -ForegroundColor Yellow
    Write-Host "Voice recognition will still work" -ForegroundColor White
}

Write-Host "✅ Package installation completed" -ForegroundColor Green

# Verify installation
Write-Host "[5/5] Verifying installation..." -ForegroundColor Yellow
$imports = @(
    @("speech_recognition", "SpeechRecognition"),
    @("pyttsx3", "pyttsx3"),
    @("psutil", "psutil")
)

foreach ($import in $imports) {
    try {
        python -c "import $($import[0]); print('✅ $($import[1]) OK')" 2>$null
        if ($LASTEXITCODE -ne 0) { throw }
    } catch {
        Write-Host "❌ $($import[1]) import failed" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "    🚀 Starting Ranjan AI Assistant" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Mode selection
Write-Host "You can choose:" -ForegroundColor White
Write-Host "  [G] GUI Mode (default) - Graphical interface" -ForegroundColor Green
Write-Host "  [C] Console Mode - Command line interface" -ForegroundColor Green  
Write-Host "  [T] Test Mode - Run basic tests first" -ForegroundColor Green
Write-Host ""

$choice = Read-Host "Enter your choice (G/C/T) or press Enter for GUI"

switch ($choice.ToUpper()) {
    "C" {
        Write-Host "Starting in Console Mode..." -ForegroundColor Green
        python main.py --console
    }
    "T" {
        Write-Host "Running basic tests..." -ForegroundColor Green
        python test_runner.py --basic
        if ($LASTEXITCODE -ne 0) {
            Write-Host ""
            Write-Host "❌ Tests failed. Check the output above for issues." -ForegroundColor Red
            Read-Host "Press Enter to exit"
            exit 1
        }
        Write-Host ""
        Write-Host "✅ Tests passed! Starting GUI mode..." -ForegroundColor Green
        python main.py
    }
    default {
        Write-Host "Starting in GUI Mode..." -ForegroundColor Green
        python main.py
    }
}

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "❌ Ranjan AI Assistant encountered an error." -ForegroundColor Red
    Write-Host "Check the error messages above for details." -ForegroundColor Yellow
    Write-Host "You can try running 'python test_runner.py --basic' to diagnose issues." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Thank you for using Ranjan AI Assistant!" -ForegroundColor Cyan
Read-Host "Press Enter to exit"