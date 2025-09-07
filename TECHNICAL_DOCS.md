# Ranjan AI Assistant - Technical Documentation

## Architecture Overview

Ranjan is a modular AI voice assistant built with Python, designed for offline operation without external API dependencies. The system follows a clean, modular architecture with separate components for different functionalities.

### System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Main Application                     │
│                     (main.py)                          │
└─────────────────────┬───────────────────────────────────┘
                      │
         ┌────────────┼────────────┐
         │            │            │
    ┌────▼───┐   ┌────▼───┐   ┌────▼───┐
    │   GUI  │   │ Wake   │   │Command │
    │Interface│   │ Word   │   │Processor│
    └────┬───┘   │Detector│   └────┬───┘
         │       └────┬───┘        │
         │            │            │
    ┌────▼─────────────▼────────────▼───┐
    │           Core Modules           │
    │                                  │
    │ ┌─────────┐ ┌─────────┐ ┌──────┐ │
    │ │  Voice  │ │   TTS   │ │System│ │
    │ │  Recog  │ │ Engine  │ │Control│ │
    │ └─────────┘ └─────────┘ └──────┘ │
    └──────────────────────────────────┘
```

## Core Components

### 1. Voice Recognition Module (`modules/voice_recognition.py`)

**Purpose**: Converts speech to text using offline capabilities

**Key Features**:
- Uses SpeechRecognition library with offline support
- Automatic microphone calibration
- Noise adjustment and filtering
- Multiple microphone support
- Timeout handling

**Main Classes**:
```python
class VoiceRecognition:
    def __init__(self, config_path)
    def listen_for_command(self, timeout=None)
    def listen_for_wake_word(self, wake_word)
    def is_microphone_available(self)
    def get_available_microphones(self)
```

**Dependencies**:
- `speech_recognition`: Core STT functionality
- `pyaudio`: Audio input handling

### 2. Text-to-Speech Module (`modules/text_to_speech.py`)

**Purpose**: Converts text to speech using offline TTS

**Key Features**:
- Uses pyttsx3 for offline TTS
- Multiple voice support
- Configurable speech rate and volume
- Blocking and non-blocking speech
- Voice selection and customization

**Main Classes**:
```python
class TextToSpeech:
    def __init__(self, config_path)
    def speak(self, text, block=True)
    def speak_response(self, response_key, custom_text=None)
    def get_available_voices(self)
    def set_voice(self, voice_id)
```

**Dependencies**:
- `pyttsx3`: Text-to-speech engine
- `comtypes`: Windows TTS support

### 3. System Control Module (`modules/system_control.py`)

**Purpose**: Provides laptop control functionality

**Key Features**:
- File and directory operations
- Application launch and management
- System information retrieval
- Screen capture and input simulation
- Power management
- Web browser control

**Main Classes**:
```python
class SystemControl:
    # File Operations
    def create_file(self, file_path, content="")
    def create_folder(self, folder_path)
    def delete_file(self, file_path)
    def list_files(self, directory_path)
    
    # Application Control
    def open_application(self, app_name)
    def close_application(self, app_name)
    def get_running_applications(self)
    
    # System Information
    def get_system_info(self)
    def get_current_time(self)
    
    # Screen Operations
    def take_screenshot(self, filename=None)
    def type_text(self, text)
    def click_mouse(self, x=None, y=None)
```

**Dependencies**:
- `psutil`: System information and process management
- `keyboard`: Keyboard automation
- `mouse`: Mouse automation
- `PIL`: Screenshot capture
- `subprocess`: Process execution

### 4. Command Processing Engine (`modules/command_processor.py`)

**Purpose**: Natural language command parsing and execution

**Key Features**:
- Regex-based pattern matching
- Natural language understanding
- Command categorization and routing
- Extensible command patterns
- Error handling and user feedback

**Command Categories**:
- File operations
- Application control
- System information
- Screen operations
- Web operations
- Power management
- General queries

**Main Classes**:
```python
class CommandProcessor:
    def __init__(self, config_path)
    def process_command(self, command_text)
    def _execute_command(self, command_type, args, original_command)
    def get_command_history(self, limit=10)
```

### 5. Wake Word Detection (`modules/wake_word.py`)

**Purpose**: Continuous listening for activation phrase

**Key Features**:
- Continuous background listening
- Low-latency detection
- Configurable wake words
- False positive reduction
- Statistics and monitoring

**Main Classes**:
```python
class WakeWordDetector:
    def __init__(self, config_path)
    def start_listening(self)
    def stop_listening(self)
    def set_callback(self, callback_function)
    def test_wake_word(self, timeout=10)
```

### 6. GUI Interface (`gui/interface.py`)

**Purpose**: Graphical user interface

**Key Features**:
- Real-time status monitoring
- Manual command input
- Settings configuration
- Activity logging
- Visual feedback

**Main Classes**:
```python
class AssistantGUI:
    def __init__(self, assistant_instance=None)
    def run(self)
    def log_message(self, message, message_type)
    def on_wake_word_detected(self)

class SettingsWindow:
    def __init__(self, parent, assistant)
    # Voice, wake word, and system settings
```

## Configuration System

### Configuration File Structure (`config/settings.json`)

```json
{
    "assistant_name": "Ranjan",
    "wake_word": "hey ranjan",
    "voice_settings": {
        "speech_rate": 150,
        "volume": 0.8,
        "voice_id": 0
    },
    "recognition_settings": {
        "timeout": 5,
        "phrase_timeout": 0.3,
        "energy_threshold": 300
    },
    "system_settings": {
        "auto_start": false,
        "minimize_to_tray": true,
        "log_commands": true
    },
    "responses": {
        "greeting": "Hello! I'm Ranjan...",
        "goodbye": "Goodbye! Have a great day!",
        "error": "I'm sorry, I didn't understand...",
        "command_executed": "Command executed successfully!",
        "wake_acknowledged": "Yes, I'm listening!"
    }
}
```

## Data Flow

### 1. Wake Word Detection Flow
```
Audio Input → Voice Recognition → Wake Word Check → Callback Trigger
```

### 2. Command Processing Flow
```
Voice Input → STT → Command Parser → System Control → TTS Response
```

### 3. GUI Interaction Flow
```
User Action → GUI Event → Command Processing → Status Update → Visual Feedback
```

## Threading Model

The application uses multiple threads for concurrent operations:

1. **Main Thread**: GUI event loop
2. **Wake Word Thread**: Continuous listening
3. **Command Processing Thread**: Command execution
4. **TTS Thread**: Non-blocking speech synthesis

## Error Handling Strategy

### Graceful Degradation
- Microphone unavailable → Manual input only
- TTS failure → Text responses only
- System control failure → Error feedback

### Logging Levels
- `DEBUG`: Detailed execution flow
- `INFO`: Normal operations
- `WARNING`: Recoverable issues
- `ERROR`: Serious problems
- `CRITICAL`: System failures

## Performance Considerations

### Memory Usage
- Base memory footprint: ~50MB
- Peak usage during operation: ~100MB
- Automatic cleanup of old logs and screenshots

### CPU Usage
- Idle: <5% CPU
- Active listening: 10-15% CPU
- Command processing: 20-30% CPU (brief spikes)

### Optimization Techniques
- Efficient regex compilation
- Resource pooling for TTS engines
- Lazy loading of heavy modules
- Background thread management

## Security Features

### Offline Operation
- No external API calls
- Local speech processing
- No data transmission

### File System Safety
- Path validation and sanitization
- Permission checking
- Safe file operations with error handling

### Process Isolation
- Controlled subprocess execution
- Timeout enforcement
- Resource limit enforcement

## Extension Points

### Adding New Commands
1. Add pattern to `CommandProcessor._init_command_patterns()`
2. Implement handler in `CommandProcessor._execute_command()`
3. Add corresponding system control function if needed

### Custom Voice Responses
1. Edit `config/settings.json` responses section
2. Add new response keys
3. Use `TextToSpeech.speak_response()` with new keys

### New System Controls
1. Add method to `SystemControl` class
2. Add command pattern to processor
3. Add error handling and logging

## Testing Framework

### Test Categories
1. **Unit Tests**: Individual module testing
2. **Integration Tests**: Component interaction
3. **System Tests**: End-to-end functionality
4. **Performance Tests**: Resource usage monitoring

### Test Runner (`test_runner.py`)
```bash
python test_runner.py          # Full test suite
python test_runner.py --basic  # Basic functionality
```

## Deployment Considerations

### Distribution
- Portable Python application
- No installation required
- Self-contained dependencies

### System Requirements
- Windows 10/11 (primary target)
- Python 3.7+ with pip
- Minimum 2GB RAM
- Audio input/output devices

### Performance Tuning
- Adjust recognition thresholds for environment
- Optimize wake word sensitivity
- Configure appropriate timeouts
- Regular log rotation

## Future Enhancement Areas

### Potential Improvements
1. **Advanced NLP**: Machine learning-based command understanding
2. **Voice Training**: User-specific voice model training
3. **Plugin System**: Modular command extensions
4. **Multi-language Support**: Internationalization
5. **Cloud Sync**: Optional cloud backup of preferences
6. **Mobile Integration**: Companion mobile app

### Architecture Evolution
- Microservices architecture for scalability
- Event-driven communication
- Plugin marketplace
- Advanced AI integration options

This technical documentation provides the foundation for understanding, maintaining, and extending the Ranjan AI Assistant system.