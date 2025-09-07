"""
Text-to-Speech Module for Ranjan AI Assistant
Handles speech synthesis using offline TTS capabilities
"""

import pyttsx3
import json
import logging
import threading
import queue
import time
from pathlib import Path

class TextToSpeech:
    def __init__(self, config_path="config/settings.json"):
        """Initialize text-to-speech with configuration"""
        self.config = self._load_config(config_path)
        self.engine = pyttsx3.init()
        self.is_speaking = False
        
        # Thread-safe TTS queue
        self._speech_queue = queue.Queue()
        self._tts_thread = None
        self._stop_tts = threading.Event()
        self._tts_lock = threading.Lock()
        
        self._configure_voice()
        self._start_tts_thread()
        
        logging.info("Text-to-Speech initialized successfully")
    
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
            "voice_settings": {
                "speech_rate": 150,
                "volume": 0.8,
                "voice_id": 0
            },
            "responses": {
                "greeting": "Hello! I'm Ranjan, your AI assistant.",
                "goodbye": "Goodbye! Have a great day!",
                "error": "I'm sorry, I didn't understand that command.",
                "command_executed": "Command executed successfully!",
                "wake_acknowledged": "Yes, I'm listening!"
            }
        }
    
    def _configure_voice(self):
        """Configure voice settings"""
        try:
            # Set speech rate
            self.engine.setProperty('rate', self.config["voice_settings"]["speech_rate"])
            
            # Set volume
            self.engine.setProperty('volume', self.config["voice_settings"]["volume"])
            
            # Set voice (if available)
            voices = self.engine.getProperty('voices')
            if voices and len(voices) > self.config["voice_settings"]["voice_id"]:
                voice_id = self.config["voice_settings"]["voice_id"]
                self.engine.setProperty('voice', voices[voice_id].id)
                logging.info(f"Voice set to: {voices[voice_id].name}")
            
        except Exception as e:
            logging.error(f"Error configuring voice: {e}")
    
    def _start_tts_thread(self):
        """Start the dedicated TTS thread"""
        if self._tts_thread is None or not self._tts_thread.is_alive():
            self._stop_tts.clear()
            self._tts_thread = threading.Thread(target=self._tts_worker, daemon=True)
            self._tts_thread.start()
    
    def _tts_worker(self):
        """Worker thread for TTS operations"""
        while not self._stop_tts.is_set():
            try:
                # Get speech task from queue with timeout
                task = self._speech_queue.get(timeout=1)
                if task is None:  # Shutdown signal
                    break
                
                text, block_event = task
                self.is_speaking = True
                
                # Use the engine safely in this dedicated thread
                self.engine.say(text)
                self.engine.runAndWait()
                
                self.is_speaking = False
                
                # Signal completion if blocking was requested
                if block_event:
                    block_event.set()
                    
                self._speech_queue.task_done()
                
            except queue.Empty:
                continue
            except Exception as e:
                logging.error(f"Error in TTS worker: {e}")
                self.is_speaking = False
                if 'block_event' in locals() and block_event:
                    block_event.set()
    
    def speak(self, text, block=True):
        """
        Convert text to speech
        
        Args:
            text: Text to speak
            block: Whether to wait for speech completion
            
        Returns:
            bool: True if speech started successfully
        """
        try:
            if not text:
                return False
            
            logging.info(f"Speaking: {text}")
            
            # Start TTS thread if not running
            self._start_tts_thread()
            
            if block:
                # Create event for blocking
                block_event = threading.Event()
                self._speech_queue.put((text, block_event))
                
                # Wait for completion
                block_event.wait(timeout=30)  # 30 second timeout
            else:
                # Non-blocking - just queue the text
                self._speech_queue.put((text, None))
            
            return True
            
        except Exception as e:
            logging.error(f"Error during speech synthesis: {e}")
            self.is_speaking = False
            return False
    
    def speak_response(self, response_key, custom_text=None, block=True):
        """
        Speak a predefined response or custom text
        
        Args:
            response_key: Key from config responses
            custom_text: Custom text to speak instead
            block: Whether to wait for speech completion
            
        Returns:
            bool: True if speech started successfully
        """
        if custom_text:
            return self.speak(custom_text, block=block)
        
        try:
            text = self.config["responses"].get(response_key, "Response not configured.")
            return self.speak(text, block=block)
        except Exception as e:
            logging.error(f"Error speaking response '{response_key}': {e}")
            return False
    
    def stop_speaking(self):
        """Stop current speech"""
        try:
            # Clear the speech queue
            while not self._speech_queue.empty():
                try:
                    self._speech_queue.get_nowait()
                    self._speech_queue.task_done()
                except queue.Empty:
                    break
            
            # Stop the engine
            self.engine.stop()
            self.is_speaking = False
            logging.info("Speech stopped")
            return True
        except Exception as e:
            logging.error(f"Error stopping speech: {e}")
            return False
    
    def shutdown(self):
        """Shutdown the TTS system"""
        try:
            self.stop_speaking()
            self._stop_tts.set()
            
            # Signal shutdown to worker thread
            self._speech_queue.put(None)
            
            if self._tts_thread and self._tts_thread.is_alive():
                self._tts_thread.join(timeout=2)
            
            logging.info("TTS system shutdown")
        except Exception as e:
            logging.error(f"Error shutting down TTS: {e}")
    
    def get_available_voices(self):
        """Get list of available voices"""
        try:
            voices = self.engine.getProperty('voices')
            voice_list = []
            for i, voice in enumerate(voices):
                voice_info = {
                    'id': i,
                    'name': voice.name,
                    'language': getattr(voice, 'languages', ['Unknown'])[0] if hasattr(voice, 'languages') else 'Unknown',
                    'gender': getattr(voice, 'gender', 'Unknown')
                }
                voice_list.append(voice_info)
            return voice_list
        except Exception as e:
            logging.error(f"Error getting voice list: {e}")
            return []
    
    def set_voice(self, voice_id):
        """
        Set voice by ID
        
        Args:
            voice_id: Index of voice to use
            
        Returns:
            bool: True if voice set successfully
        """
        try:
            voices = self.engine.getProperty('voices')
            if voices and 0 <= voice_id < len(voices):
                self.engine.setProperty('voice', voices[voice_id].id)
                logging.info(f"Voice changed to: {voices[voice_id].name}")
                return True
            else:
                logging.error(f"Invalid voice ID: {voice_id}")
                return False
        except Exception as e:
            logging.error(f"Error setting voice: {e}")
            return False
    
    def set_rate(self, rate):
        """
        Set speech rate
        
        Args:
            rate: Speech rate (words per minute)
            
        Returns:
            bool: True if rate set successfully
        """
        try:
            self.engine.setProperty('rate', rate)
            logging.info(f"Speech rate set to: {rate}")
            return True
        except Exception as e:
            logging.error(f"Error setting speech rate: {e}")
            return False
    
    def set_volume(self, volume):
        """
        Set speech volume
        
        Args:
            volume: Volume level (0.0 to 1.0)
            
        Returns:
            bool: True if volume set successfully
        """
        try:
            volume = max(0.0, min(1.0, volume))  # Clamp between 0 and 1
            self.engine.setProperty('volume', volume)
            logging.info(f"Volume set to: {volume}")
            return True
        except Exception as e:
            logging.error(f"Error setting volume: {e}")
            return False
    
    def get_current_settings(self):
        """Get current voice settings"""
        try:
            return {
                'rate': self.engine.getProperty('rate'),
                'volume': self.engine.getProperty('volume'),
                'voice': self.engine.getProperty('voice')
            }
        except Exception as e:
            logging.error(f"Error getting current settings: {e}")
            return {}

# Test function for the module
def test_text_to_speech():
    """Test the text-to-speech functionality"""
    print("Testing Text-to-Speech Module...")
    
    tts = TextToSpeech()
    
    print("Available voices:")
    voices = tts.get_available_voices()
    for voice in voices:
        print(f"ID: {voice['id']}, Name: {voice['name']}, Language: {voice['language']}")
    
    print("\nCurrent settings:")
    settings = tts.get_current_settings()
    print(f"Rate: {settings.get('rate')}")
    print(f"Volume: {settings.get('volume')}")
    
    print("\nTesting speech...")
    tts.speak("Hello! I am Ranjan, your AI assistant. This is a test of the text-to-speech system.")
    
    print("\nTesting response speaking...")
    tts.speak_response("greeting")

if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    test_text_to_speech()