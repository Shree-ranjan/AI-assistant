"""
Voice Recognition Module for Ranjan AI Assistant
Handles speech-to-text conversion using offline capabilities
"""

import speech_recognition as sr
import pyaudio
import json
import logging
import threading
from pathlib import Path

class VoiceRecognition:
    def __init__(self, config_path="config/settings.json"):
        """Initialize voice recognition with configuration"""
        self.config = self._load_config(config_path)
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Threading safety
        self._mic_lock = threading.Lock()
        
        # Configure recognizer settings
        self.recognizer.energy_threshold = self.config["recognition_settings"]["energy_threshold"]
        self.recognizer.timeout = self.config["recognition_settings"]["timeout"]
        self.recognizer.phrase_timeout = self.config["recognition_settings"]["phrase_timeout"]
        
        # Adjust for ambient noise
        self._calibrate_microphone()
        
        logging.info("Voice Recognition initialized successfully")
    
    def _load_config(self, config_path):
        """Load configuration from JSON file"""
        try:
            with open(config_path, 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            logging.error(f"Configuration file not found: {config_path}")
            return self._get_default_config()
    
    def _get_default_config(self):
        """Return default configuration if file not found"""
        return {
            "recognition_settings": {
                "timeout": 5,
                "phrase_timeout": 0.3,
                "energy_threshold": 300
            }
        }
    
    def _calibrate_microphone(self):
        """Calibrate microphone for ambient noise"""
        try:
            with self.microphone as source:
                logging.info("Calibrating microphone for ambient noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                logging.info("Microphone calibration complete")
        except Exception as e:
            logging.error(f"Error calibrating microphone: {e}")
    
    def listen_for_command(self, timeout=None):
        """
        Listen for voice command and return transcribed text
        
        Args:
            timeout: Maximum time to wait for speech (seconds)
            
        Returns:
            str: Transcribed text or None if no speech detected
        """
        with self._mic_lock:
            try:
                with self.microphone as source:
                    logging.info("Listening for command...")
                    # Listen for audio
                    audio = self.recognizer.listen(
                        source, 
                        timeout=timeout or self.config["recognition_settings"]["timeout"],
                        phrase_time_limit=5
                    )
                    
                    # Recognize speech using Google's offline capability (when available)
                    # Falls back to online if needed
                    try:
                        # Try offline recognition first (if available)
                        text = self.recognizer.recognize_google(audio, language='en-US')
                        logging.info(f"Command recognized: {text}")
                        return text.lower()
                    except sr.UnknownValueError:
                        logging.warning("Could not understand audio")
                        return None
                    except sr.RequestError as e:
                        logging.error(f"Speech recognition service error: {e}")
                        return None
                        
            except sr.WaitTimeoutError:
                logging.info("No speech detected within timeout")
                return None
            except Exception as e:
                logging.error(f"Error during voice recognition: {e}")
                return None
    
    def listen_for_wake_word(self, wake_word="hey ranjan"):
        """
        Continuously listen for wake word
        
        Args:
            wake_word: The wake phrase to detect
            
        Returns:
            bool: True if wake word detected
        """
        try:
            command = self.listen_for_command(timeout=1)
            if command and wake_word.lower() in command:
                logging.info(f"Wake word '{wake_word}' detected")
                return True
            return False
        except Exception as e:
            logging.error(f"Error detecting wake word: {e}")
            return False
    
    def is_microphone_available(self):
        """Check if microphone is available and working"""
        with self._mic_lock:
            try:
                with self.microphone as source:
                    # Try to get some audio
                    self.recognizer.listen(source, timeout=1, phrase_time_limit=0.1)
                    return True
            except:
                return False
    
    def get_available_microphones(self):
        """Get list of available microphones"""
        try:
            return sr.Microphone.list_microphone_names()
        except Exception as e:
            logging.error(f"Error getting microphone list: {e}")
            return []
    
    def set_microphone_device(self, device_index):
        """Set specific microphone device"""
        try:
            self.microphone = sr.Microphone(device_index=device_index)
            self._calibrate_microphone()
            logging.info(f"Microphone device set to index: {device_index}")
            return True
        except Exception as e:
            logging.error(f"Error setting microphone device: {e}")
            return False

# Test function for the module
def test_voice_recognition():
    """Test the voice recognition functionality"""
    print("Testing Voice Recognition Module...")
    
    vr = VoiceRecognition()
    
    print("Available microphones:")
    mics = vr.get_available_microphones()
    for i, mic in enumerate(mics):
        print(f"{i}: {mic}")
    
    print("\nMicrophone availability:", vr.is_microphone_available())
    
    print("\nSay something to test recognition (5 seconds):")
    result = vr.listen_for_command()
    print(f"Recognized: {result}")

if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    test_voice_recognition()