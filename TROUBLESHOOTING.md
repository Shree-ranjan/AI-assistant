# Ranjan AI Assistant - Troubleshooting Guide

## 🚨 Common Issues and Solutions

### Issue 1: start_ranjan.bat not working

**Problem**: The batch file fails with import errors or package installation issues.

**Solutions**:

#### Option A: Use the Simple Launcher
Use [start_ranjan_simple.bat](file://d:\personal_projects\Data%20Science\AI%20Assistant\start_ranjan_simple.bat) instead:
```bash
# Double-click this file or run in Command Prompt
start_ranjan_simple.bat
```

#### Option B: Use PowerShell Launcher  
Use [start_ranjan.ps1](file://d:\personal_projects\Data%20Science\AI%20Assistant\start_ranjan.ps1) for better Windows 10/11 support:
```powershell
# Right-click and "Run with PowerShell" or run in PowerShell
.\start_ranjan.ps1
```

#### Option C: Manual Installation
```bash
# Install packages manually
pip install SpeechRecognition==3.14.3 pyttsx3==2.99 psutil keyboard mouse Pillow opencv-python typing-extensions standard-aifc audioop-lts

# Run the application
python main.py
```

### Issue 2: Python 3.13 Compatibility

**Problem**: Import errors with newer Python versions (especially `aifc` module not found).

**Solution**: Install compatibility packages:
```bash
pip install typing-extensions standard-aifc audioop-lts
pip install SpeechRecognition==3.14.3
```

### Issue 3: Microphone Not Working

**Problem**: Voice recognition fails or microphone not detected.

**Solutions**:
1. **Check Windows Permissions**:
   - Go to Settings > Privacy & Security > Microphone
   - Allow apps to access microphone
   - Allow desktop apps to access microphone

2. **Test Microphone**:
   ```bash
   python -c "from modules.voice_recognition import VoiceRecognition; vr = VoiceRecognition(); print('Mic available:', vr.is_microphone_available())"
   ```

3. **Use Manual Input**: The GUI has a text input field - you can type commands directly.

### Issue 4: Package Installation Failures

**Problem**: pip install fails for certain packages.

**Solutions**:

#### For PyAudio issues:
```bash
# PyAudio is optional - voice recognition works without it
# If it fails to install, that's OK - the app will still work
```

#### For permission issues:
```bash
# Install to user directory
pip install --user [package-name]

# Or run as administrator
# Right-click Command Prompt -> "Run as administrator"
```

#### For network issues:
```bash
# Use different index
pip install -i https://pypi.org/simple/ [package-name]
```

### Issue 5: GUI Crashes or Freezes

**Problem**: GUI window becomes unresponsive.

**Solutions**:
1. **Use Console Mode**:
   ```bash
   python main.py --console
   ```

2. **Test Components**:
   ```bash
   python test_runner.py --basic
   ```

3. **Check System Resources**: Close other applications to free up memory.

### Issue 6: Voice Commands Not Recognized

**Problem**: Assistant doesn't respond to voice commands.

**Solutions**:
1. **Check Wake Word**: Say "Hey Ranjan" clearly and wait for acknowledgment
2. **Reduce Background Noise**: Use in quiet environment
3. **Microphone Position**: Speak 12-18 inches from microphone
4. **Test Recognition**:
   ```bash
   python -c "from modules.voice_recognition import VoiceRecognition; vr = VoiceRecognition(); print('Say something:'); result = vr.listen_for_command(5); print('Heard:', result)"
   ```

### Issue 7: Text-to-Speech Not Working

**Problem**: Assistant doesn't speak responses.

**Solutions**:
1. **Check Audio Output**: Ensure speakers/headphones are connected
2. **Test TTS**:
   ```bash
   python -c "from modules.text_to_speech import TextToSpeech; tts = TextToSpeech(); tts.speak('Test message')"
   ```
3. **Check Volume**: Adjust system volume and TTS volume in settings

## 🛠️ Diagnostic Commands

### Quick Health Check
```bash
python test_runner.py --basic
```

### Test Individual Components
```bash
# Test voice recognition
python modules/voice_recognition.py

# Test text-to-speech  
python modules/text_to_speech.py

# Test system control
python modules/system_control.py

# Test command processor
python modules/command_processor.py
```

### Check Dependencies
```bash
# Check Python version
python --version

# Check installed packages
pip list | findstr -i "speech recognition pyttsx3 psutil"

# Test imports
python -c "import speech_recognition, pyttsx3, psutil, keyboard, mouse; print('All core packages OK')"
```

## 🔧 Environment Issues

### Windows Version Compatibility
- **Windows 10/11**: Fully supported
- **Windows 8/7**: May have limited functionality
- **PowerShell**: Use `.ps1` launcher for better experience

### Python Version Compatibility
- **Python 3.13**: ✅ Supported (use updated packages)
- **Python 3.9-3.12**: ✅ Fully supported
- **Python 3.7-3.8**: ✅ Supported with minor limitations
- **Python 3.6 and below**: ❌ Not supported

### Antivirus Issues
Some antivirus software may block:
- Keyboard/mouse automation
- System command execution
- File operations

**Solution**: Add the project folder to antivirus exclusions.

## 📞 Getting Additional Help

### Log Files
Check these files for detailed error information:
- `logs/ranjan_assistant.log`
- Console output from batch files

### System Information
Gather this info when reporting issues:
```bash
# Get system info
python -c "from utils.helpers import get_system_info; import json; print(json.dumps(get_system_info(), indent=2))"

# Get Python info
python -c "import sys; print('Python:', sys.version); print('Platform:', sys.platform)"
```

### Last Resort
If nothing works, try the minimal manual approach:
```bash
# Install only essential packages
pip install SpeechRecognition pyttsx3

# Run basic test
python -c "import speech_recognition, pyttsx3; print('Basic packages work')"

# Start in console mode
python main.py --console
```

### Issue 8: Threading Errors During Wake Word Processing

**Problem**: Errors like "audio source already inside a context manager" or "run loop already started".

**Solutions**:
These threading issues have been fixed in the latest version. If you still encounter them:

1. **Restart the Application**: Close and restart Ranjan completely
2. **Use Console Mode**: Less threading complexity
   ```bash
   python main.py --console
   ```
3. **Check for Multiple Instances**: Ensure only one Ranjan instance is running
4. **Update Code**: Make sure you have the latest version with threading fixes

### Issue 9: Wake Word Detection Problems

**Problem**: Wake word "Hey Ranjan" not being detected consistently.

**Solutions**:
1. **Speak Clearly**: Enunciate "Hey Ranjan" clearly with a slight pause
2. **Reduce Background Noise**: Use in a quiet environment
3. **Check Microphone**: Ensure microphone is working and not muted
4. **Test Wake Word**:
   ```bash
   python -c "from modules.wake_word import WakeWordDetector; detector = WakeWordDetector(); detector.test_wake_word(10)"
   ```
5. **Adjust Microphone Settings**: Try different microphone devices

1. **Always run the test first**: `python test_runner.py --basic`
2. **Use console mode for debugging**: `python main.py --console`
3. **Check Windows permissions** for microphone access
4. **Run as administrator** if you get permission errors
5. **Close other voice applications** (Cortana, etc.) to avoid conflicts
6. **Use a good quality microphone** for better recognition
7. **Keep Windows audio drivers updated**

---

**Still having issues?** Check the detailed logs in the `logs/` folder or run the diagnostic commands above to pinpoint the problem.

## 💡 Tips for Success

1. **Always run the test first**: `python test_runner.py --basic`
2. **Use console mode for debugging**: `python main.py --console`
3. **Check Windows permissions** for microphone access
4. **Run as administrator** if you get permission errors
5. **Close other voice applications** (Cortana, etc.) to avoid conflicts
6. **Use a good quality microphone** for better recognition
7. **Keep Windows audio drivers updated**
8. **Restart the application** if you encounter threading errors
9. **Ensure only one instance** of Ranjan is running
10. **Check for Python 3.13 compatibility** - use the fixed launchers