"""
Main Application for Ranjan AI Assistant
Coordinates all modules and provides the main entry point
"""

import os
import sys
import json
import logging
import threading
from pathlib import Path

# Add project root to path for imports
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import our modules
from modules.voice_recognition import VoiceRecognition
from modules.text_to_speech import TextToSpeech
from modules.system_control import SystemControl
from modules.command_processor import CommandProcessor
from modules.wake_word import WakeWordDetector
from gui.interface import AssistantGUI

class RanjanAssistant:
    def __init__(self, config_path="config/settings.json"):
        """Initialize Ranjan AI Assistant"""
        self.config_path = config_path
        self.config = self._load_config()
        
        # Initialize components
        self.voice_recognition = None
        self.tts = None
        self.system_control = None
        self.command_processor = None
        self.wake_detector = None
        self.gui = None
        
        # State variables
        self.is_running = False
        self.is_processing_command = False
        
        # Initialize logging
        self._setup_logging()
        
        # Initialize all components
        self._initialize_components()
        
        logging.info("Ranjan AI Assistant initialized successfully")
    
    def _load_config(self):
        """Load configuration from JSON file"""
        try:
            with open(self.config_path, 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            logging.error(f"Configuration file not found: {self.config_path}")
            return self._create_default_config()
    
    def _create_default_config(self):
        """Create default configuration"""
        default_config = {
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
                "auto_start": False,
                "minimize_to_tray": True,
                "log_commands": True
            },
            "responses": {
                "greeting": "Hello! I'm Ranjan, your AI assistant. How can I help you today?",
                "goodbye": "Goodbye! Have a great day!",
                "error": "I'm sorry, I didn't understand that command. Could you please repeat?",
                "command_executed": "Command executed successfully!",
                "wake_acknowledged": "Yes, I'm listening!"
            }
        }
        
        # Save default config
        try:
            os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
            with open(self.config_path, 'w') as file:
                json.dump(default_config, file, indent=4)
            logging.info("Default configuration created")
        except Exception as e:
            logging.error(f"Error creating default config: {e}")
        
        return default_config
    
    def _setup_logging(self):
        """Setup logging configuration"""
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        
        log_file = log_dir / "ranjan_assistant.log"
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler(sys.stdout)
            ]
        )
    
    def _initialize_components(self):
        """Initialize all assistant components"""
        try:
            # Initialize components in order
            logging.info("Initializing Voice Recognition...")
            self.voice_recognition = VoiceRecognition(self.config_path)
            
            logging.info("Initializing Text-to-Speech...")
            self.tts = TextToSpeech(self.config_path)
            
            logging.info("Initializing System Control...")
            self.system_control = SystemControl()
            
            logging.info("Initializing Command Processor...")
            self.command_processor = CommandProcessor(self.config_path)
            
            logging.info("Initializing Wake Word Detector...")
            self.wake_detector = WakeWordDetector(self.config_path)
            self.wake_detector.set_callback(self._on_wake_word_detected)
            
            logging.info("Initializing GUI...")
            self.gui = AssistantGUI(self)
            
            logging.info("All components initialized successfully")
            
        except Exception as e:
            logging.error(f"Error initializing components: {e}")
            raise
    
    def _on_wake_word_detected(self):
        """Callback for when wake word is detected"""
        if self.is_processing_command:
            logging.info("Already processing command, ignoring wake word")
            return
        
        try:
            self.is_processing_command = True
            
            # Notify GUI
            if self.gui:
                self.gui.on_wake_word_detected()
            
            # Acknowledge wake word
            self.speak_response("wake_acknowledged", block=False)
            
            # Listen for command
            logging.info("Listening for command after wake word...")
            command = self.voice_recognition.listen_for_command(timeout=10)
            
            if command:
                logging.info(f"Command received: {command}")
                
                # Notify GUI
                if self.gui:
                    self.gui.on_command_received(command)
                
                # Process command
                success, response = self.command_processor.process_command(command)
                
                # Provide response
                if self.gui:
                    self.gui.on_response_generated(response, success)
                
                # Speak response
                self.speak(response, block=False)
                
            else:
                logging.info("No command received after wake word")
                self.speak("I didn't hear anything. Please try again.", block=False)
                
        except Exception as e:
            logging.error(f"Error processing wake word: {e}")
            self.speak("Sorry, I encountered an error. Please try again.", block=False)
        
        finally:
            self.is_processing_command = False
    
    def start_listening(self):
        """Start wake word listening"""
        try:
            if self.wake_detector.start_listening():
                self.is_running = True
                logging.info("Started listening for wake word")
                
                # Audio feedback for starting listening
                if self.config.get("voice_settings", {}).get("speak_confirmations", True):
                    self.tts.speak_response("listening_started", block=False)
                
                return True
            else:
                logging.error("Failed to start wake word detection")
                return False
        except Exception as e:
            logging.error(f"Error starting listening: {e}")
            return False
    
    def stop_listening(self):
        """Stop wake word listening"""
        try:
            if self.wake_detector.stop_listening():
                self.is_running = False
                logging.info("Stopped listening for wake word")
                
                # Audio feedback for stopping listening
                if self.config.get("voice_settings", {}).get("speak_confirmations", True):
                    self.tts.speak_response("listening_stopped", block=False)
                
                return True
            else:
                logging.error("Failed to stop wake word detection")
                return False
        except Exception as e:
            logging.error(f"Error stopping listening: {e}")
            return False
    
    def process_text_command(self, command_text):
        """Process a text command directly (for GUI input)"""
        try:
            logging.info(f"Processing text command: {command_text}")
            success, response = self.command_processor.process_command(command_text)
            return success, response
        except Exception as e:
            logging.error(f"Error processing text command: {e}")
            return False, f"Error processing command: {e}"
    
    def speak(self, text, block=False):
        """Make the assistant speak"""
        try:
            return self.tts.speak(text, block=block)
        except Exception as e:
            logging.error(f"Error speaking: {e}")
            return False
    
    def speak_response(self, response_key, custom_text=None, block=False):
        """Make the assistant speak a configured response"""
        try:
            # Check if audio responses are enabled
            if not self.config.get("voice_settings", {}).get("always_speak_responses", True):
                return True
            
            return self.tts.speak_response(response_key, custom_text, block=block)
        except Exception as e:
            logging.error(f"Error speaking response: {e}")
            return False
    
    def speak_if_enabled(self, text, setting_key="always_speak_responses", block=False):
        """Speak text only if the specified setting is enabled"""
        try:
            if self.config.get("voice_settings", {}).get(setting_key, True):
                return self.speak(text, block=block)
            return True
        except Exception as e:
            logging.error(f"Error in conditional speaking: {e}")
            return False
    
    def toggle_audio_responses(self):
        """Toggle audio responses on/off"""
        try:
            current_setting = self.config.get("voice_settings", {}).get("always_speak_responses", True)
            new_setting = not current_setting
            
            # Update the setting
            if "voice_settings" not in self.config:
                self.config["voice_settings"] = {}
            self.config["voice_settings"]["always_speak_responses"] = new_setting
            
            # Save to file
            try:
                import json
                with open("config/settings.json", 'w') as f:
                    json.dump(self.config, f, indent=4)
            except Exception as e:
                logging.error(f"Error saving config: {e}")
            
            status = "enabled" if new_setting else "disabled"
            message = f"Audio responses {status}"
            
            logging.info(message)
            
            # Always speak this toggle confirmation
            if new_setting:  # If we just enabled audio
                self.tts.speak(message, block=False)
            
            return new_setting
            
        except Exception as e:
            logging.error(f"Error toggling audio responses: {e}")
            return None
    
    def get_audio_status(self):
        """Get current audio response status"""
        return self.config.get("voice_settings", {}).get("always_speak_responses", True)
        """Get current status of the assistant"""
        return {
            "is_running": self.is_running,
            "is_processing_command": self.is_processing_command,
            "wake_detector_stats": self.wake_detector.get_detection_stats() if self.wake_detector else {},
            "microphone_available": self.voice_recognition.is_microphone_available() if self.voice_recognition else False
        }
    
    def run_gui(self):
        """Run the GUI application"""
        try:
            if self.gui:
                # Provide startup audio feedback
                if self.config.get("voice_settings", {}).get("speak_system_messages", False):
                    self.speak_response("startup", block=False)
                
                # Auto-start listening if configured
                if self.config.get("system_settings", {}).get("auto_start", False):
                    self.start_listening()
                
                # Start GUI
                self.gui.run()
            else:
                logging.error("GUI not initialized")
        except Exception as e:
            logging.error(f"Error running GUI: {e}")
    
    def run_console(self):
        """Run in console mode without GUI"""
        try:
            print(f"\n🤖 {self.config['assistant_name']} AI Assistant - Console Mode")
            print("=" * 50)
            print("Commands:")
            print("- 'start' : Start wake word listening")
            print("- 'stop'  : Stop wake word listening") 
            print("- 'test'  : Test voice recognition")
            print("- 'say <text>' : Make assistant speak")
            print("- 'audio' : Toggle audio responses on/off")
            print("- 'status' : Show status")
            print("- 'quit'  : Exit")
            print("- Or type any command for the assistant")
            print("=" * 50)
            
            while True:
                try:
                    user_input = input("\n> ").strip()
                    
                    if not user_input:
                        continue
                    
                    if user_input.lower() == 'quit':
                        break
                    elif user_input.lower() == 'start':
                        if self.start_listening():
                            print("✅ Started listening for wake word")
                        else:
                            print("❌ Failed to start listening")
                    elif user_input.lower() == 'stop':
                        if self.stop_listening():
                            print("✅ Stopped listening")
                        else:
                            print("❌ Failed to stop listening")
                    elif user_input.lower() == 'test':
                        print("🎤 Testing voice recognition (speak something)...")
                        result = self.voice_recognition.listen_for_command(timeout=5)
                        if result:
                            print(f"✅ Recognized: '{result}'")
                            self.speak(f"I heard you say: {result}")
                        else:
                            print("❌ No speech detected")
                    elif user_input.lower().startswith('say '):
                        text = user_input[4:]
                        self.speak(text)
                        print(f"🔊 Speaking: {text}")
                    elif user_input.lower() == 'audio':
                        audio_status = self.toggle_audio_responses()
                        if audio_status is not None:
                            status_text = "enabled" if audio_status else "disabled"
                            print(f"🔊 Audio responses {status_text}")
                        else:
                            print("❌ Failed to toggle audio")
                    elif user_input.lower() == 'status':
                        status = self.get_status()
                        print(f"📊 Status:")
                        print(f"  - Running: {status['is_running']}")
                        print(f"  - Processing: {status['is_processing_command']}")
                        print(f"  - Microphone: {status['microphone_available']}")
                        print(f"  - Audio Responses: {self.get_audio_status()}")
                    else:
                        # Process as assistant command
                        success, response = self.process_text_command(user_input)
                        if success:
                            print(f"✅ {response}")
                        else:
                            print(f"❌ {response}")
                        
                        # Speak response
                        self.speak(response, block=False)
                
                except KeyboardInterrupt:
                    break
                except Exception as e:
                    print(f"❌ Error: {e}")
            
            print("\n👋 Goodbye!")
            
        except Exception as e:
            logging.error(f"Error in console mode: {e}")
        finally:
            self.stop_listening()
    
    def shutdown(self):
        """Shutdown the assistant"""
        try:
            logging.info("Shutting down Ranjan Assistant...")
            
            # Stop listening
            self.stop_listening()
            
            # Stop TTS
            if self.tts:
                self.tts.shutdown()
            
            logging.info("Assistant shutdown complete")
            
        except Exception as e:
            logging.error(f"Error during shutdown: {e}")


def main():
    """Main entry point"""
    try:
        # Create assistant instance
        assistant = RanjanAssistant()
        
        # Check command line arguments
        if len(sys.argv) > 1 and sys.argv[1] == '--console':
            # Run in console mode
            assistant.run_console()
        else:
            # Run with GUI (default)
            assistant.run_gui()
        
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
    except Exception as e:
        logging.error(f"Fatal error: {e}")
        print(f"Fatal error: {e}")
    finally:
        try:
            if 'assistant' in locals():
                assistant.shutdown()
        except:
            pass


if __name__ == "__main__":
    main()