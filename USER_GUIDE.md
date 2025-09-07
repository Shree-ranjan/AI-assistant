# Ranjan AI Assistant - User Guide

## Overview

Ranjan is a comprehensive AI voice assistant that can control your laptop through voice commands without requiring external API keys. It operates completely offline, making it secure and private.

## Quick Start

### Prerequisites
- Windows 10/11
- Python 3.7 or higher
- Microphone and speakers
- Internet connection (only for initial setup)

### Installation

1. **Download the project** to your desired location
2. **Run the setup script**:
   - Double-click `start_ranjan.bat` OR
   - Open PowerShell in the project folder and run: `python main.py`

### First Run

1. The application will install required packages automatically
2. A GUI window will open showing the Ranjan interface
3. Click "🎤 Start Listening" to enable wake word detection
4. Say "Hey Ranjan" followed by your command

## Voice Commands

### Wake Word
- **"Hey Ranjan"** - Activates the assistant

### File Operations
- "Create a file called test.txt"
- "Create a folder called projects"
- "Delete the file test.txt"
- "List files in Documents"
- "Copy file1.txt to backup folder"

### Application Control
- "Open notepad"
- "Open calculator"
- "Open Chrome"
- "Close notepad"
- "Launch Word"

### System Information
- "What time is it?"
- "What date is it today?"
- "Show system information"
- "System status"

### Screen Operations
- "Take a screenshot"
- "Type hello world"

### Web Operations
- "Open website google.com"
- "Search for Python tutorials"
- "Go to YouTube"

### Power Management
- "Shutdown the computer" (10-second delay)
- "Restart the system" (10-second delay)
- "Lock the screen"

### General Commands
- "Hello" / "Hi" - Greeting
- "Help" - Show available commands
- "Goodbye" - Exit conversation

## GUI Interface

### Main Window Features

1. **Control Panel**
   - 🎤 Start/Stop Listening - Toggle wake word detection
   - 🧪 Test Voice - Test voice recognition and TTS
   - ⚙️ Settings - Open settings window

2. **Status Indicators**
   - 🟢 Listening Status - Shows if wake word detection is active
   - 🔊 Speaking Status - Shows when assistant is speaking
   - 🎤 Microphone Status - Shows microphone availability

3. **Chat Log**
   - Displays all commands and responses
   - Color-coded messages (User, Assistant, System, Errors)
   - Auto-scrolling

4. **Manual Input**
   - Type commands directly without using voice
   - Press Enter or click Send to execute

### Settings Window

Access via the ⚙️ Settings button:

- **Voice Settings**: Speech rate, volume, voice selection
- **Wake Word**: Customize wake phrase
- **System Settings**: Auto-start, logging preferences

## Console Mode

For advanced users, run in console mode:
```bash
python main.py --console
```

Console commands:
- `start` - Start wake word listening
- `stop` - Stop listening
- `test` - Test voice recognition
- `say <text>` - Make assistant speak
- `status` - Show current status
- `quit` - Exit application

## Troubleshooting

### Common Issues

1. **Microphone Not Working**
   - Check Windows microphone permissions
   - Ensure microphone is not muted
   - Test microphone in Windows settings

2. **Voice Recognition Issues**
   - Speak clearly and at normal pace
   - Reduce background noise
   - Check microphone positioning

3. **TTS Not Working**
   - Check speaker/headphone connections
   - Adjust volume in settings
   - Verify Windows audio services are running

4. **Permission Errors**
   - Run as administrator for system operations
   - Check file/folder permissions
   - Ensure antivirus isn't blocking the application

### Error Messages

- **"Assistant not initialized"**: Restart the application
- **"Microphone not available"**: Check microphone connection and permissions
- **"Command not understood"**: Try rephrasing or check command syntax

## Advanced Configuration

### Configuration File
Located at: `config/settings.json`

Key settings:
```json
{
  "wake_word": "hey ranjan",
  "voice_settings": {
    "speech_rate": 150,
    "volume": 0.8
  },
  "system_settings": {
    "auto_start": false,
    "log_commands": true
  }
}
```

### Log Files
- Application logs: `logs/ranjan_assistant.log`
- Screenshots: `screenshots/` folder

## Security & Privacy

- **Completely Offline**: No data sent to external servers
- **No API Keys Required**: All processing happens locally
- **Privacy-First**: Voice data processed locally only
- **Secure**: No external network access for core functionality

## System Requirements

### Minimum
- Windows 10
- Python 3.7+
- 2GB RAM
- Microphone
- 500MB disk space

### Recommended
- Windows 11
- Python 3.9+
- 4GB RAM
- Good quality microphone
- 1GB disk space

## Supported Applications

### Built-in Support
- Notepad, Calculator, Paint
- Chrome, Firefox, Edge
- File Explorer, CMD, PowerShell
- Control Panel, Settings
- Microsoft Office applications

### Custom Applications
You can open any installed application by name:
- "Open [application name]"

## File Operations

### Supported Locations
- Desktop, Documents, Downloads
- Any accessible drive (C:, D:, etc.)
- Network drives (if mounted)
- Custom paths

### File Types
- Text files (.txt, .log, etc.)
- Images (.png, .jpg, etc.)
- Documents (.docx, .pdf, etc.)
- Any file type your system supports

## Tips for Best Experience

### Voice Commands
1. Speak clearly and at normal pace
2. Use the exact wake word: "Hey Ranjan"
3. Pause briefly after the wake word
4. Use natural language

### Environment
1. Minimize background noise
2. Use a good quality microphone
3. Ensure stable microphone positioning
4. Close to microphone (12-18 inches)

### Performance
1. Close unnecessary applications
2. Ensure sufficient RAM
3. Keep the application updated
4. Regular system restarts

## Customization

### Adding New Commands
Edit `modules/command_processor.py` to add new command patterns.

### Changing Wake Word
Use the Settings window or edit `config/settings.json`.

### Voice Customization
- Multiple voices available in settings
- Adjustable speech rate and volume
- Language support (system dependent)

## Support & Updates

### Getting Help
1. Check this user guide
2. Review log files for errors
3. Run test suite: `python test_runner.py`
4. Check system requirements

### Self-Diagnosis
Run the built-in test: `python test_runner.py --basic`

This comprehensive guide should help you get the most out of your Ranjan AI Assistant!