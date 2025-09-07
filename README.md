# 🤖 Ranjan - AI Voice Assistant

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)]()
[![License](https://img.shields.io/badge/License-MIT-green.svg)]()
[![Offline](https://img.shields.io/badge/Operation-Offline-orange.svg)]()

A comprehensive AI Assistant that responds to voice commands and can control your laptop **without requiring external API keys**. Built with Python for complete offline operation, ensuring privacy and security.

## ✨ Key Features

- 🎤 **Offline Voice Recognition** - No internet required for speech processing
- 🔊 **Complete Audio Responses** - All interactions include audio feedback
- 🎵 **Advanced Text-to-Speech** - Multiple voice options with customizable settings
- 💻 **Comprehensive System Control** - Files, applications, system information, and more
- 🎯 **Wake Word Detection** - "Hey Ranjan" activation with customizable phrases
- 🖥️ **Modern GUI Interface** - Easy-to-use graphical interface with real-time feedback
- 🔧 **Highly Configurable** - Customize voice, commands, and behavior
- 📁 **Smart File Management** - Create, delete, copy, and organize files and folders
- 🌐 **Application Control** - Launch and manage applications with voice commands
- 🔒 **Privacy-First** - All processing happens locally, no data sent anywhere
- ⚡ **High Performance** - Optimized for responsiveness and low resource usage

## 🚀 Quick Start

### Prerequisites
- Windows 10/11
- Python 3.7 or higher
- Microphone and speakers

### Easy Installation

1. **Download/Clone** this repository
2. **Choose your launcher**:
   - **Windows 10/11**: Double-click `start_ranjan.bat` (recommended)
   - **PowerShell users**: Right-click `start_ranjan.ps1` → "Run with PowerShell"
   - **Simple version**: Double-click `start_ranjan_simple.bat` (if main launcher fails)
   
   *The script will automatically set up a virtual environment and install all dependencies*

### Alternative Installation

```bash
# Clone the repository
git clone [repository-url]
cd "AI Assistant"

# Install dependencies
pip install SpeechRecognition==3.14.3 pyttsx3==2.99 psutil keyboard mouse Pillow opencv-python typing-extensions standard-aifc audioop-lts

# Run the application
python main.py
```

### Troubleshooting

If you encounter issues with the launcher:
1. See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for detailed solutions
2. Try the simple launcher: `start_ranjan_simple.bat`
3. Use console mode: `python main.py --console`
4. Run basic test: `python test_runner.py --basic`

## 🎯 Voice Commands Examples

### Getting Started
- **"Hey Ranjan"** - Wake up the assistant
- **"Hey Ranjan, help"** - Show available commands
- **"Hey Ranjan, hello"** - Greeting

### File Operations
- "Hey Ranjan, create a file called notes.txt"
- "Hey Ranjan, create a folder called projects"
- "Hey Ranjan, delete the file test.txt"
- "Hey Ranjan, list files in Documents"
- "Hey Ranjan, copy readme.txt to backup folder"

### Application Control
- "Hey Ranjan, open notepad"
- "Hey Ranjan, launch calculator"
- "Hey Ranjan, start Chrome"
- "Hey Ranjan, close Word"

### System Information
- "Hey Ranjan, what time is it?"
- "Hey Ranjan, show system information"
- "Hey Ranjan, what's today's date?"

### Screen & Input
- "Hey Ranjan, take a screenshot"
- "Hey Ranjan, type hello world"

### Web Operations
- "Hey Ranjan, open website google.com"
- "Hey Ranjan, search for Python tutorials"

### Power Management
- "Hey Ranjan, lock the screen"
- "Hey Ranjan, shutdown the computer"
- "Hey Ranjan, restart the system"

## 🖥️ Interface Options

### GUI Mode (Default)
```bash
python main.py
```
- Modern graphical interface
- Real-time status monitoring
- Visual command log
- Settings configuration
- Manual text input option

### Console Mode
```bash
python main.py --console
```
- Command-line interface
- Direct command testing
- Advanced debugging
- Lightweight operation

## 🏠 Project Structure

```
AI Assistant/
├── main.py                 # Main application entry point
├── start_ranjan.bat        # Windows launcher (recommended)
├── start_ranjan_simple.bat # Simple launcher (backup)
├── start_ranjan.ps1        # PowerShell launcher
├── test_runner.py          # Comprehensive test suite
├── requirements.txt        # Python dependencies
├── USER_GUIDE.md          # Detailed user documentation
├── TECHNICAL_DOCS.md      # Technical architecture documentation
├── TROUBLESHOOTING.md     # Problem solving guide
├── modules/
│   ├── voice_recognition.py # Speech-to-text module
│   ├── text_to_speech.py   # Text-to-speech module
│   ├── system_control.py   # System control functions
│   ├── command_processor.py # Command parsing and execution
│   └── wake_word.py        # Wake word detection
├── gui/
│   └── interface.py        # GUI components
├── config/
│   └── settings.json       # Configuration file
└── utils/
    └── helpers.py          # Utility functions
```

## 🔋 Dependencies

### Core Libraries
- **SpeechRecognition** - Offline speech-to-text
- **pyttsx3** - Text-to-speech engine
- **pyaudio** - Audio input/output
- **psutil** - System information and process control
- **tkinter** - GUI framework (included with Python)

### Additional Libraries
- **keyboard** - Keyboard automation
- **mouse** - Mouse control
- **Pillow** - Image processing for screenshots
- **opencv-python** - Computer vision utilities

## 🧪 Testing

### Run All Tests
```bash
python test_runner.py
```

### Quick Functionality Test
```bash
python test_runner.py --basic
```

### Individual Module Tests
```bash
python modules/text_to_speech.py
python modules/voice_recognition.py
python modules/system_control.py
```

## ⚙️ Configuration

### Voice Settings
- **Speech Rate**: 50-300 WPM
- **Volume**: 0.0-1.0
- **Voice Selection**: Multiple system voices

### Wake Word Customization
- Default: "Hey Ranjan"
- Customizable to any phrase
- Supports variations and mispronunciations

### System Behavior
- Auto-start listening
- Command logging
- Minimize to system tray
- Screenshot storage location

## 🔒 Privacy & Security

- **✅ 100% Offline Operation** - No external API calls
- **✅ Local Processing** - All speech recognition happens on your device
- **✅ No Data Collection** - Nothing is sent to external servers
- **✅ Secure File Operations** - Safe file handling with permission checks
- **✅ Process Isolation** - Controlled system command execution

## 👏 Supported Applications

### Built-in Support
- **Productivity**: Notepad, Calculator, Paint, Control Panel
- **Browsers**: Chrome, Firefox, Edge
- **System**: File Explorer, Command Prompt, PowerShell, Task Manager
- **Microsoft Office**: Word, Excel, PowerPoint, Outlook

### Custom Applications
Open any installed application by name:
- "Hey Ranjan, open [any application name]"

## 🛫 System Requirements

### Minimum
- Windows 10
- Python 3.7+
- 2GB RAM
- Built-in microphone
- 500MB free disk space

### Recommended
- Windows 11
- Python 3.9+
- 4GB RAM
- External microphone
- 1GB free disk space

## 🛠️ Troubleshooting

### Common Issues

1. **Microphone Issues**
   ```bash
   # Test microphone availability
   python -c "from modules.voice_recognition import VoiceRecognition; print(VoiceRecognition().is_microphone_available())"
   ```

2. **Permission Errors**
   - Run as administrator for system operations
   - Check Windows microphone permissions

3. **Package Installation Issues**
   ```bash
   # Manual package installation
   pip install --upgrade pip
   pip install -r requirements.txt --force-reinstall
   ```

### Getting Help
1. Check `logs/ranjan_assistant.log` for detailed error information
2. Run the test suite to identify issues
3. Review the `USER_GUIDE.md` for detailed usage instructions
4. Check `TECHNICAL_DOCS.md` for architecture details

## 🎆 Advanced Features

### Power User Options
- **Console Mode**: Full command-line control
- **Custom Command Patterns**: Extend with new voice commands
- **API Integration**: Add custom integrations (while maintaining offline core)
- **Automation Scripts**: Chain multiple commands
- **Voice Macros**: Record and replay command sequences

### Developer Features
- **Modular Architecture**: Easy to extend and modify
- **Comprehensive Logging**: Detailed execution tracking
- **Test Framework**: Automated testing for all components
- **Configuration Management**: JSON-based settings
- **Error Handling**: Graceful degradation and recovery

## 🔍 Documentation

- **[AUDIO_FEATURES.md](AUDIO_FEATURES.md)** - Complete guide to audio responses and voice control
- **[USER_GUIDE.md](USER_GUIDE.md)** - Complete user manual with examples
- **[TECHNICAL_DOCS.md](TECHNICAL_DOCS.md)** - Architecture and development guide
- **Inline Documentation** - Comprehensive code comments
- **Test Examples** - Working examples in test files

## 🌟 Getting Started

1. **Download** the project to your computer
2. **Run** `start_ranjan.bat` for automatic setup
3. **Click** "Start Listening" in the GUI
4. **Say** "Hey Ranjan, hello" to test
5. **Explore** the commands in the help section

## 👨‍💻 Author

Created as a portfolio project showcasing:
- **Advanced Python Programming**
- **AI/ML Integration** 
- **System Automation**
- **Software Engineering Best Practices**
- **User Interface Design**
- **Offline AI Solutions**

Perfect for demonstrating technical expertise in AI, system programming, and software architecture on professional platforms like LinkedIn.

## 📝 License

This project is available under the MIT License. See LICENSE file for details.

## 🚀 Future Enhancements

- 🤖 Advanced NLP with local language models
- 📱 Mobile companion app
- 🔌 Plugin system for custom commands
- 🌍 Multi-language support
- 📊 Analytics and usage insights
- ☁️ Optional cloud sync for settings

---

**Ready to give Ranjan a try? Download and run `start_ranjan.bat` to begin!**