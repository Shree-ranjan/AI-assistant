"""
Wake Word Detection Module for Ranjan AI Assistant
Handles continuous listening for the wake phrase "Hey Ranjan"
"""

import threading
import time
import logging
import json
from modules.voice_recognition import VoiceRecognition

class WakeWordDetector:
    def __init__(self, config_path="config/settings.json"):
        """Initialize wake word detector"""
        self.config = self._load_config(config_path)
        self.voice_recognition = VoiceRecognition(config_path)
        
        # Wake word settings
        self.wake_word = self.config.get("wake_word", "hey ranjan").lower()
        self.is_listening = False
        self.is_active = False
        self.detection_thread = None
        self.callback_function = None
        
        # Detection statistics
        self.detection_count = 0
        self.false_positives = 0
        self.last_detection_time = None
        
        logging.info(f"Wake Word Detector initialized with wake word: '{self.wake_word}'")
    
    def _load_config(self, config_path):
        """Load configuration from JSON file"""
        try:
            with open(config_path, 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            logging.error(f"Configuration file not found: {config_path}")
            return {"wake_word": "hey ranjan"}
    
    def set_callback(self, callback_function):
        """
        Set callback function to be called when wake word is detected
        
        Args:
            callback_function: Function to call when wake word detected
        """
        self.callback_function = callback_function
        logging.info("Wake word callback function set")
    
    def start_listening(self):
        """Start continuous wake word detection"""
        if self.is_listening:
            logging.warning("Wake word detection is already running")
            return False
        
        try:
            self.is_listening = True
            self.is_active = True
            
            # Start detection thread
            self.detection_thread = threading.Thread(target=self._detection_loop, daemon=True)
            self.detection_thread.start()
            
            logging.info("Wake word detection started")
            return True
            
        except Exception as e:
            logging.error(f"Error starting wake word detection: {e}")
            self.is_listening = False
            self.is_active = False
            return False
    
    def stop_listening(self):
        """Stop wake word detection"""
        if not self.is_listening:
            logging.warning("Wake word detection is not running")
            return False
        
        try:
            self.is_listening = False
            self.is_active = False
            
            # Wait for thread to finish
            if self.detection_thread and self.detection_thread.is_alive():
                self.detection_thread.join(timeout=2)
            
            logging.info("Wake word detection stopped")
            return True
            
        except Exception as e:
            logging.error(f"Error stopping wake word detection: {e}")
            return False
    
    def pause_detection(self):
        """Temporarily pause detection (but keep thread running)"""
        self.is_active = False
        logging.info("Wake word detection paused")
    
    def resume_detection(self):
        """Resume detection after pause"""
        if self.is_listening:
            self.is_active = True
            logging.info("Wake word detection resumed")
        else:
            logging.warning("Cannot resume - detection is not running")
    
    def _detection_loop(self):
        """Main detection loop running in separate thread"""
        consecutive_failures = 0
        max_failures = 10
        
        logging.info("Wake word detection loop started")
        
        while self.is_listening:
            try:
                if not self.is_active:
                    time.sleep(0.1)  # Short sleep when paused
                    continue
                
                # Listen for wake word with short timeout
                if self._detect_wake_word():
                    self._handle_wake_word_detected()
                    consecutive_failures = 0
                else:
                    # Small delay to prevent overwhelming the system
                    time.sleep(0.1)
                
            except Exception as e:
                consecutive_failures += 1
                logging.error(f"Error in wake word detection loop: {e}")
                
                # If too many consecutive failures, stop detection
                if consecutive_failures >= max_failures:
                    logging.error("Too many consecutive failures, stopping wake word detection")
                    self.is_listening = False
                    break
                
                # Wait longer after failures
                time.sleep(1)
        
        logging.info("Wake word detection loop ended")
    
    def _detect_wake_word(self):
        """
        Detect wake word using voice recognition
        
        Returns:
            bool: True if wake word detected
        """
        try:
            # Use a shorter timeout for wake word detection
            command = self.voice_recognition.listen_for_command(timeout=1)
            
            if command and self._is_wake_word_in_command(command):
                return True
            
            return False
            
        except Exception as e:
            # Don't log every timeout as an error (they're expected)
            if "timeout" not in str(e).lower():
                logging.error(f"Error detecting wake word: {e}")
            return False
    
    def _is_wake_word_in_command(self, command):
        """
        Check if the wake word is present in the command
        
        Args:
            command: The recognized command text
            
        Returns:
            bool: True if wake word found
        """
        if not command:
            return False
        
        command = command.lower().strip()
        
        # Simple word matching
        if self.wake_word in command:
            return True
        
        # Alternative wake word variations
        wake_variations = [
            "hey ranjan",
            "hi ranjan", 
            "hello ranjan",
            "ranjan",
            "hey ranzan",  # Common mispronunciation
            "hey rangan",  # Common mispronunciation
        ]
        
        for variation in wake_variations:
            if variation in command:
                return True
        
        return False
    
    def _handle_wake_word_detected(self):
        """Handle when wake word is detected"""
        try:
            current_time = time.time()
            
            # Prevent rapid repeated detections (debounce)
            if (self.last_detection_time and 
                current_time - self.last_detection_time < 2.0):
                return
            
            self.detection_count += 1
            self.last_detection_time = current_time
            
            logging.info(f"Wake word '{self.wake_word}' detected! (Count: {self.detection_count})")
            
            # Call the callback function if set
            if self.callback_function:
                try:
                    # Temporarily pause detection to avoid interference
                    self.pause_detection()
                    
                    # Call the callback
                    self.callback_function()
                    
                    # Resume detection after a short delay
                    time.sleep(1)
                    self.resume_detection()
                    
                except Exception as e:
                    logging.error(f"Error in wake word callback: {e}")
                    self.resume_detection()
        
        except Exception as e:
            logging.error(f"Error handling wake word detection: {e}")
    
    def set_wake_word(self, new_wake_word):
        """
        Change the wake word
        
        Args:
            new_wake_word: New wake word to use
            
        Returns:
            bool: True if successfully changed
        """
        try:
            self.wake_word = new_wake_word.lower().strip()
            logging.info(f"Wake word changed to: '{self.wake_word}'")
            return True
        except Exception as e:
            logging.error(f"Error setting wake word: {e}")
            return False
    
    def get_detection_stats(self):
        """Get detection statistics"""
        return {
            'detection_count': self.detection_count,
            'false_positives': self.false_positives,
            'last_detection_time': self.last_detection_time,
            'is_listening': self.is_listening,
            'is_active': self.is_active,
            'current_wake_word': self.wake_word
        }
    
    def reset_stats(self):
        """Reset detection statistics"""
        self.detection_count = 0
        self.false_positives = 0
        self.last_detection_time = None
        logging.info("Detection statistics reset")
    
    def is_microphone_working(self):
        """Check if microphone is working for wake word detection"""
        return self.voice_recognition.is_microphone_available()
    
    def test_wake_word(self, timeout=10):
        """
        Test wake word detection for a specified time
        
        Args:
            timeout: Time to test in seconds
            
        Returns:
            bool: True if wake word was detected during test
        """
        print(f"Testing wake word detection for {timeout} seconds...")
        print(f"Say '{self.wake_word}' to test detection")
        
        test_start = time.time()
        initial_count = self.detection_count
        
        # Temporarily set a test callback
        original_callback = self.callback_function
        detected = False
        
        def test_callback():
            nonlocal detected
            detected = True
            print("Wake word detected!")
        
        self.set_callback(test_callback)
        
        # Start detection if not already running
        was_listening = self.is_listening
        if not was_listening:
            self.start_listening()
        
        # Wait for detection or timeout
        while time.time() - test_start < timeout and not detected:
            time.sleep(0.1)
        
        # Restore original state
        self.set_callback(original_callback)
        if not was_listening:
            self.stop_listening()
        
        if detected:
            print("Wake word test: PASSED")
            return True
        else:
            print("Wake word test: FAILED (no detection)")
            return False

# Test function for the module
def test_wake_word_detector():
    """Test the wake word detector functionality"""
    print("Testing Wake Word Detector Module...")
    
    def on_wake_word():
        print("🎉 Wake word callback triggered!")
    
    detector = WakeWordDetector()
    detector.set_callback(on_wake_word)
    
    print(f"Wake word: '{detector.wake_word}'")
    print("Microphone working:", detector.is_microphone_working())
    
    # Test wake word detection
    detector.test_wake_word(timeout=5)
    
    print("\nDetection stats:", detector.get_detection_stats())

if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    test_wake_word_detector()