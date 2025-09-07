"""
GUI Interface for Ranjan AI Assistant
Provides a graphical user interface for the voice assistant
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import time
import json
import logging
from datetime import datetime
from pathlib import Path

class AssistantGUI:
    def __init__(self, assistant_instance=None):
        """Initialize the GUI"""
        self.assistant = assistant_instance
        self.root = tk.Tk()
        self.is_listening = False
        self.is_speaking = False
        
        # Initialize GUI components
        self._setup_window()
        self._create_widgets()
        self._setup_styles()
        
        logging.info("Assistant GUI initialized")
    
    def _setup_window(self):
        """Setup main window properties"""
        self.root.title("Ranjan - AI Assistant")
        self.root.geometry("800x600")
        self.root.minsize(600, 400)
        
        # Set window icon (if available)
        try:
            # You can add an icon file here
            # self.root.iconbitmap("icon.ico")
            pass
        except:
            pass
        
        # Configure grid weights for responsive design
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
    
    def _setup_styles(self):
        """Setup custom styles for widgets"""
        style = ttk.Style()
        
        # Configure styles
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        style.configure('Status.TLabel', font=('Arial', 10))
        style.configure('Big.TButton', font=('Arial', 12, 'bold'))
    
    def _create_widgets(self):
        """Create and arrange GUI widgets"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        main_frame.grid_rowconfigure(2, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="🤖 Ranjan AI Assistant", style='Title.TLabel')
        title_label.grid(row=0, column=0, pady=(0, 20))
        
        # Control Panel
        control_frame = ttk.LabelFrame(main_frame, text="Controls", padding="10")
        control_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        control_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        # Main control buttons
        self.listen_button = ttk.Button(
            control_frame, 
            text="🎤 Start Listening", 
            command=self._toggle_listening,
            style='Big.TButton'
        )
        self.listen_button.grid(row=0, column=0, padx=5, pady=5, sticky=(tk.W, tk.E))
        
        self.test_button = ttk.Button(
            control_frame, 
            text="🧪 Test Voice", 
            command=self._test_voice
        )
        self.test_button.grid(row=0, column=1, padx=5, pady=5, sticky=(tk.W, tk.E))
        
        self.settings_button = ttk.Button(
            control_frame, 
            text="⚙️ Settings", 
            command=self._open_settings
        )
        self.settings_button.grid(row=0, column=2, padx=5, pady=5, sticky=(tk.W, tk.E))
        
        # Status indicators
        status_frame = ttk.Frame(control_frame)
        status_frame.grid(row=1, column=0, columnspan=3, pady=(10, 0), sticky=(tk.W, tk.E))
        status_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        self.listening_status = ttk.Label(status_frame, text="🔴 Not Listening", style='Status.TLabel')
        self.listening_status.grid(row=0, column=0)
        
        self.speaking_status = ttk.Label(status_frame, text="🔇 Silent", style='Status.TLabel')
        self.speaking_status.grid(row=0, column=1)
        
        self.microphone_status = ttk.Label(status_frame, text="🎤 Checking...", style='Status.TLabel')
        self.microphone_status.grid(row=0, column=2)
        
        # Chat/Log Area
        chat_frame = ttk.LabelFrame(main_frame, text="Assistant Log", padding="10")
        chat_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        chat_frame.grid_rowconfigure(0, weight=1)
        chat_frame.grid_columnconfigure(0, weight=1)
        
        # Chat display
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame, 
            wrap=tk.WORD, 
            height=15,
            font=('Consolas', 10)
        )
        self.chat_display.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Input area
        input_frame = ttk.Frame(main_frame)
        input_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        input_frame.grid_columnconfigure(0, weight=1)
        
        # Text input for manual commands
        self.command_entry = ttk.Entry(input_frame, font=('Arial', 10))
        self.command_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        self.command_entry.bind('<Return>', self._manual_command)
        
        self.send_button = ttk.Button(input_frame, text="Send", command=self._manual_command)
        self.send_button.grid(row=0, column=1)
        
        # Bottom status bar
        self.status_bar = ttk.Label(main_frame, text="Ready", relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.grid(row=4, column=0, sticky=(tk.W, tk.E))
        
        # Initialize status
        self._update_microphone_status()
    
    def set_assistant(self, assistant_instance):
        """Set the assistant instance"""
        self.assistant = assistant_instance
        self.log_message("Assistant instance connected", "SYSTEM")
    
    def _toggle_listening(self):
        """Toggle wake word listening"""
        if not self.assistant:
            messagebox.showerror("Error", "Assistant not initialized!")
            return
        
        try:
            if not self.is_listening:
                # Start listening
                if self.assistant.start_listening():
                    self.is_listening = True
                    self.listen_button.config(text="🛑 Stop Listening")
                    self.listening_status.config(text="🟢 Listening")
                    self.log_message("Started listening for wake word 'Hey Ranjan'", "SYSTEM")
                    self._update_status("Listening for wake word...")
                else:
                    messagebox.showerror("Error", "Failed to start listening")
            else:
                # Stop listening
                if self.assistant.stop_listening():
                    self.is_listening = False
                    self.listen_button.config(text="🎤 Start Listening")
                    self.listening_status.config(text="🔴 Not Listening")
                    self.log_message("Stopped listening", "SYSTEM")
                    self._update_status("Ready")
                else:
                    messagebox.showerror("Error", "Failed to stop listening")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error toggling listening: {e}")
            logging.error(f"Error toggling listening: {e}")
    
    def _test_voice(self):
        """Test voice recognition and TTS"""
        if not self.assistant:
            messagebox.showerror("Error", "Assistant not initialized!")
            return
        
        def test_thread():
            try:
                self.log_message("Testing voice recognition... Please speak something", "SYSTEM")
                self._update_status("Testing voice recognition...")
                
                # Test TTS first
                self.assistant.tts.speak("Voice test started. Please say something for recognition test.")
                
                # Test voice recognition
                command = self.assistant.voice_recognition.listen_for_command(timeout=5)
                
                if command:
                    self.log_message(f"Voice recognition test successful: '{command}'", "SUCCESS")
                    self.assistant.tts.speak(f"I heard you say: {command}")
                else:
                    self.log_message("Voice recognition test failed - no speech detected", "ERROR")
                    self.assistant.tts.speak("Voice recognition test completed, but no speech was detected.")
                
                self._update_status("Ready")
                
            except Exception as e:
                self.log_message(f"Voice test error: {e}", "ERROR")
                logging.error(f"Voice test error: {e}")
                self._update_status("Ready")
        
        # Run test in separate thread
        threading.Thread(target=test_thread, daemon=True).start()
    
    def _manual_command(self, event=None):
        """Process manually entered command"""
        if not self.assistant:
            messagebox.showerror("Error", "Assistant not initialized!")
            return
        
        command = self.command_entry.get().strip()
        if not command:
            return
        
        # Clear entry
        self.command_entry.delete(0, tk.END)
        
        # Log and process command
        self.log_message(f"Manual command: {command}", "USER")
        
        def process_thread():
            try:
                success, response = self.assistant.command_processor.process_command(command)
                
                if success:
                    self.log_message(f"Response: {response}", "ASSISTANT")
                    self.assistant.tts.speak(response, block=False)
                else:
                    self.log_message(f"Error: {response}", "ERROR")
                    self.assistant.tts.speak(response, block=False)
                    
            except Exception as e:
                error_msg = f"Error processing command: {e}"
                self.log_message(error_msg, "ERROR")
                logging.error(error_msg)
        
        threading.Thread(target=process_thread, daemon=True).start()
    
    def _open_settings(self):
        """Open settings window"""
        settings_window = SettingsWindow(self.root, self.assistant)
    
    def _update_microphone_status(self):
        """Update microphone status indicator"""
        def check_microphone():
            try:
                if self.assistant and hasattr(self.assistant, 'voice_recognition'):
                    if self.assistant.voice_recognition.is_microphone_available():
                        self.microphone_status.config(text="🎤 Ready")
                    else:
                        self.microphone_status.config(text="🎤 Not Available")
                else:
                    self.microphone_status.config(text="🎤 Unknown")
            except Exception as e:
                self.microphone_status.config(text="🎤 Error")
                logging.error(f"Error checking microphone: {e}")
        
        threading.Thread(target=check_microphone, daemon=True).start()
        
        # Schedule next check
        self.root.after(5000, self._update_microphone_status)
    
    def log_message(self, message, message_type="INFO"):
        """Add message to chat log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Color coding for different message types
        colors = {
            "USER": "#0066cc",
            "ASSISTANT": "#009900", 
            "SYSTEM": "#666666",
            "ERROR": "#cc0000",
            "SUCCESS": "#00aa00"
        }
        
        formatted_message = f"[{timestamp}] {message_type}: {message}\n"
        
        # Insert message with color
        self.chat_display.insert(tk.END, formatted_message)
        
        # Apply color to the last line
        if message_type in colors:
            line_start = self.chat_display.index("end-2c linestart")
            line_end = self.chat_display.index("end-1c")
            tag_name = f"tag_{message_type}"
            
            # Configure tag if not exists
            try:
                self.chat_display.tag_configure(tag_name, foreground=colors[message_type])
                self.chat_display.tag_add(tag_name, line_start, line_end)
            except:
                pass
        
        # Auto-scroll to bottom
        self.chat_display.see(tk.END)
        
        # Limit log size (keep last 1000 lines)
        lines = self.chat_display.get("1.0", tk.END).count('\n')
        if lines > 1000:
            self.chat_display.delete("1.0", "100.0")
    
    def _update_status(self, status_text):
        """Update status bar"""
        self.status_bar.config(text=status_text)
    
    def on_wake_word_detected(self):
        """Called when wake word is detected"""
        self.log_message("Wake word detected! Listening for command...", "SYSTEM")
        self._update_status("Wake word detected - listening...")
    
    def on_command_received(self, command):
        """Called when command is received"""
        self.log_message(f"Command received: {command}", "USER")
    
    def on_response_generated(self, response, success=True):
        """Called when response is generated"""
        message_type = "ASSISTANT" if success else "ERROR"
        self.log_message(f"Response: {response}", message_type)
    
    def run(self):
        """Start the GUI main loop"""
        self.log_message("Ranjan AI Assistant started", "SYSTEM")
        self.log_message("Use 'Start Listening' to enable wake word detection", "SYSTEM")
        self.log_message("You can also type commands manually below", "SYSTEM")
        self.root.mainloop()
    
    def close(self):
        """Close the application"""
        try:
            if self.assistant:
                self.assistant.stop_listening()
            self.root.destroy()
        except Exception as e:
            logging.error(f"Error closing GUI: {e}")


class SettingsWindow:
    def __init__(self, parent, assistant):
        """Initialize settings window"""
        self.parent = parent
        self.assistant = assistant
        
        # Create settings window
        self.window = tk.Toplevel(parent)
        self.window.title("Settings")
        self.window.geometry("400x500")
        self.window.resizable(False, False)
        
        # Make window modal
        self.window.transient(parent)
        self.window.grab_set()
        
        self._create_settings_widgets()
        self._load_current_settings()
    
    def _create_settings_widgets(self):
        """Create settings widgets"""
        # Main frame
        main_frame = ttk.Frame(self.window, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Voice Settings
        voice_frame = ttk.LabelFrame(main_frame, text="Voice Settings", padding="10")
        voice_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Speech Rate
        ttk.Label(voice_frame, text="Speech Rate:").grid(row=0, column=0, sticky=tk.W)
        self.rate_var = tk.IntVar(value=150)
        rate_scale = ttk.Scale(voice_frame, from_=50, to=300, variable=self.rate_var, orient=tk.HORIZONTAL)
        rate_scale.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0))
        voice_frame.grid_columnconfigure(1, weight=1)
        
        # Volume
        ttk.Label(voice_frame, text="Volume:").grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        self.volume_var = tk.DoubleVar(value=0.8)
        volume_scale = ttk.Scale(voice_frame, from_=0.0, to=1.0, variable=self.volume_var, orient=tk.HORIZONTAL)
        volume_scale.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(10, 0))
        
        # Wake Word Settings
        wake_frame = ttk.LabelFrame(main_frame, text="Wake Word Settings", padding="10")
        wake_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(wake_frame, text="Wake Word:").grid(row=0, column=0, sticky=tk.W)
        self.wake_word_var = tk.StringVar(value="hey ranjan")
        wake_entry = ttk.Entry(wake_frame, textvariable=self.wake_word_var, width=20)
        wake_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0))
        wake_frame.grid_columnconfigure(1, weight=1)
        
        # System Settings
        system_frame = ttk.LabelFrame(main_frame, text="System Settings", padding="10")
        system_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.auto_start_var = tk.BooleanVar()
        auto_start_check = ttk.Checkbutton(system_frame, text="Auto-start listening", variable=self.auto_start_var)
        auto_start_check.grid(row=0, column=0, sticky=tk.W)
        
        self.minimize_tray_var = tk.BooleanVar()
        minimize_check = ttk.Checkbutton(system_frame, text="Minimize to system tray", variable=self.minimize_tray_var)
        minimize_check.grid(row=1, column=0, sticky=tk.W)
        
        self.log_commands_var = tk.BooleanVar()
        log_check = ttk.Checkbutton(system_frame, text="Log commands", variable=self.log_commands_var)
        log_check.grid(row=2, column=0, sticky=tk.W)
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(button_frame, text="Apply", command=self._apply_settings).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(button_frame, text="Cancel", command=self.window.destroy).pack(side=tk.RIGHT)
        ttk.Button(button_frame, text="Test Voice", command=self._test_voice_settings).pack(side=tk.LEFT)
    
    def _load_current_settings(self):
        """Load current settings into the form"""
        try:
            if self.assistant and hasattr(self.assistant, 'config'):
                config = self.assistant.config
                
                # Voice settings
                voice_settings = config.get("voice_settings", {})
                self.rate_var.set(voice_settings.get("speech_rate", 150))
                self.volume_var.set(voice_settings.get("volume", 0.8))
                
                # Wake word
                self.wake_word_var.set(config.get("wake_word", "hey ranjan"))
                
                # System settings
                system_settings = config.get("system_settings", {})
                self.auto_start_var.set(system_settings.get("auto_start", False))
                self.minimize_tray_var.set(system_settings.get("minimize_to_tray", True))
                self.log_commands_var.set(system_settings.get("log_commands", True))
                
        except Exception as e:
            logging.error(f"Error loading settings: {e}")
    
    def _apply_settings(self):
        """Apply the settings"""
        try:
            if not self.assistant:
                messagebox.showerror("Error", "Assistant not available")
                return
            
            # Apply voice settings
            if hasattr(self.assistant, 'tts'):
                self.assistant.tts.set_rate(self.rate_var.get())
                self.assistant.tts.set_volume(self.volume_var.get())
            
            # Apply wake word
            if hasattr(self.assistant, 'wake_detector'):
                self.assistant.wake_detector.set_wake_word(self.wake_word_var.get())
            
            messagebox.showinfo("Success", "Settings applied successfully!")
            self.window.destroy()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error applying settings: {e}")
            logging.error(f"Error applying settings: {e}")
    
    def _test_voice_settings(self):
        """Test current voice settings"""
        try:
            if self.assistant and hasattr(self.assistant, 'tts'):
                # Temporarily apply settings for test
                current_rate = self.assistant.tts.engine.getProperty('rate')
                current_volume = self.assistant.tts.engine.getProperty('volume')
                
                self.assistant.tts.set_rate(self.rate_var.get())
                self.assistant.tts.set_volume(self.volume_var.get())
                
                self.assistant.tts.speak("This is a test of the voice settings.", block=False)
                
                # Restore original settings
                self.assistant.tts.set_rate(current_rate)
                self.assistant.tts.set_volume(current_volume)
            else:
                messagebox.showerror("Error", "Text-to-speech not available")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error testing voice: {e}")


# Test function for the GUI
def test_gui():
    """Test the GUI without full assistant"""
    app = AssistantGUI()
    app.log_message("GUI test mode - assistant not connected", "SYSTEM")
    app.run()


if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    test_gui()