"""
Command Processing Engine for Ranjan AI Assistant
Handles natural language command parsing and execution
"""

import re
import json
import logging
from pathlib import Path
from datetime import datetime
from modules.system_control import SystemControl

class CommandProcessor:
    def __init__(self, config_path="config/settings.json"):
        """Initialize command processor"""
        self.config = self._load_config(config_path)
        self.system_control = SystemControl()
        self.command_history = []
        
        # Initialize command patterns
        self._init_command_patterns()
        
        logging.info("Command Processor initialized successfully")
    
    def _load_config(self, config_path):
        """Load configuration from JSON file"""
        try:
            with open(config_path, 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            logging.error(f"Configuration file not found: {config_path}")
            return {"assistant_name": "Ranjan"}
    
    def _init_command_patterns(self):
        """Initialize command patterns for natural language processing"""
        self.patterns = {
            # File operations
            'create_file': [
                r'create (?:a )?file (?:called |named )?(.+)',
                r'make (?:a )?file (?:called |named )?(.+)',
                r'new file (.+)',
            ],
            'create_folder': [
                r'create (?:a )?folder (?:called |named )?(.+)',
                r'make (?:a )?folder (?:called |named )?(.+)',
                r'new folder (.+)',
                r'create (?:a )?directory (?:called |named )?(.+)',
            ],
            'delete_file': [
                r'delete (?:the )?file (.+)',
                r'remove (?:the )?file (.+)',
            ],
            'delete_folder': [
                r'delete (?:the )?folder (.+)',
                r'remove (?:the )?folder (.+)',
                r'delete (?:the )?directory (.+)',
            ],
            'list_files': [
                r'list files in (.+)',
                r'show files in (.+)',
                r'what files are in (.+)',
                r'show me (?:the )?files in (.+)',
            ],
            'copy_file': [
                r'copy (.+) to (.+)',
                r'copy file (.+) to (.+)',
            ],
            'move_file': [
                r'move (.+) to (.+)',
                r'move file (.+) to (.+)',
            ],
            
            # Application operations
            'open_app': [
                r'open (.+)',
                r'launch (.+)',
                r'start (.+)',
                r'run (.+)',
            ],
            'close_app': [
                r'close (.+)',
                r'quit (.+)',
                r'exit (.+)',
                r'kill (.+)',
            ],
            
            # System information
            'system_info': [
                r'(?:show|get|tell me) system (?:info|information)',
                r'system status',
                r'computer (?:info|information)',
                r'hardware (?:info|information)',
            ],
            'time': [
                r'what time is it',
                r'current time',
                r'tell me the time',
                r'what\'s the time',
                r'time please',
            ],
            'date': [
                r'what date is it',
                r'current date',
                r'tell me the date',
                r'what\'s the date',
                r'today\'s date',
            ],
            
            # Screen operations
            'screenshot': [
                r'take (?:a )?screenshot',
                r'capture (?:the )?screen',
                r'screenshot',
            ],
            
            # Web operations
            'open_website': [
                r'open (?:the )?website (.+)',
                r'go to (.+)',
                r'visit (.+)',
                r'browse to (.+)',
            ],
            'search_web': [
                r'search (?:for )?(.+)',
                r'google (.+)',
                r'look up (.+)',
                r'find (.+) on (?:the )?web',
            ],
            
            # Power operations
            'shutdown': [
                r'shutdown (?:the )?(?:computer|system|pc)',
                r'turn off (?:the )?(?:computer|system|pc)',
                r'power off',
            ],
            'restart': [
                r'restart (?:the )?(?:computer|system|pc)',
                r'reboot (?:the )?(?:computer|system|pc)',
            ],
            'lock': [
                r'lock (?:the )?(?:computer|system|pc)',
                r'lock screen',
            ],
            
            # Typing operations
            'type_text': [
                r'type (.+)',
                r'write (.+)',
                r'input (.+)',
            ],
            
            # General queries
            'greeting': [
                r'hello',
                r'hi',
                r'hey',
                r'good morning',
                r'good afternoon',
                r'good evening',
            ],
            'goodbye': [
                r'goodbye',
                r'bye',
                r'see you later',
                r'exit',
                r'quit',
            ],
            'help': [
                r'help',
                r'what can you do',
                r'commands',
                r'assistance',
            ],
        }
    
    def process_command(self, command_text):
        """
        Process a natural language command and execute it
        
        Args:
            command_text: The command text to process
            
        Returns:
            tuple: (success, response_text)
        """
        try:
            if not command_text:
                return False, "No command provided"
            
            # Clean and normalize the command
            command_text = command_text.lower().strip()
            
            # Remove wake word if present
            wake_word = self.config.get("wake_word", "hey ranjan").lower()
            if command_text.startswith(wake_word):
                command_text = command_text[len(wake_word):].strip()
                if command_text.startswith(','):
                    command_text = command_text[1:].strip()
            
            # Log the command
            self.command_history.append({
                'command': command_text,
                'timestamp': datetime.now().isoformat()
            })
            
            logging.info(f"Processing command: {command_text}")
            
            # Find matching pattern and execute command
            for command_type, patterns in self.patterns.items():
                for pattern in patterns:
                    match = re.search(pattern, command_text, re.IGNORECASE)
                    if match:
                        return self._execute_command(command_type, match.groups(), command_text)
            
            # If no pattern matches, try some general responses
            return self._handle_unknown_command(command_text)
            
        except Exception as e:
            logging.error(f"Error processing command: {e}")
            return False, f"Error processing command: {e}"
    
    def _execute_command(self, command_type, args, original_command):
        """Execute the identified command"""
        try:
            if command_type == 'create_file':
                filename = args[0].strip()
                return self.system_control.create_file(filename)
            
            elif command_type == 'create_folder':
                folder_name = args[0].strip()
                return self.system_control.create_folder(folder_name)
            
            elif command_type == 'delete_file':
                filename = args[0].strip()
                return self.system_control.delete_file(filename)
            
            elif command_type == 'delete_folder':
                folder_name = args[0].strip()
                return self.system_control.delete_folder(folder_name)
            
            elif command_type == 'list_files':
                directory = args[0].strip()
                success, files = self.system_control.list_files(directory)
                if success:
                    if files:
                        file_list = "\n".join(files[:10])  # Limit to first 10 files
                        if len(files) > 10:
                            file_list += f"\n... and {len(files) - 10} more files"
                        return True, f"Files in {directory}:\n{file_list}"
                    else:
                        return True, f"No files found in {directory}"
                else:
                    return False, files
            
            elif command_type == 'copy_file':
                source, destination = args[0].strip(), args[1].strip()
                return self.system_control.copy_file(source, destination)
            
            elif command_type == 'move_file':
                source, destination = args[0].strip(), args[1].strip()
                return self.system_control.move_file(source, destination)
            
            elif command_type == 'open_app':
                app_name = args[0].strip()
                return self.system_control.open_application(app_name)
            
            elif command_type == 'close_app':
                app_name = args[0].strip()
                return self.system_control.close_application(app_name)
            
            elif command_type == 'system_info':
                success, info = self.system_control.get_system_info()
                if success:
                    response = f"System Information:\n"
                    response += f"CPU Usage: {info['cpu']['usage']}%\n"
                    response += f"Memory Usage: {info['memory']['percent']}% ({info['memory']['available']:.1f}GB available)\n"
                    response += f"Disk Usage: {info['disk']['percent']}% ({info['disk']['free']:.1f}GB free)"
                    return True, response
                else:
                    return False, info
            
            elif command_type in ['time', 'date']:
                success, time_info = self.system_control.get_current_time()
                if success:
                    if command_type == 'time':
                        return True, f"Current time is {time_info['time']}"
                    else:
                        return True, f"Today is {time_info['day']}, {time_info['date']}"
                else:
                    return False, time_info
            
            elif command_type == 'screenshot':
                return self.system_control.take_screenshot()
            
            elif command_type == 'open_website':
                url = args[0].strip()
                return self.system_control.open_website(url)
            
            elif command_type == 'search_web':
                query = args[0].strip()
                return self.system_control.search_web(query)
            
            elif command_type == 'shutdown':
                return self.system_control.shutdown_system(10)  # 10 second delay
            
            elif command_type == 'restart':
                return self.system_control.restart_system(10)  # 10 second delay
            
            elif command_type == 'lock':
                return self.system_control.lock_system()
            
            elif command_type == 'type_text':
                text = args[0].strip()
                return self.system_control.type_text(text)
            
            elif command_type == 'greeting':
                return True, self.config.get("responses", {}).get("greeting", "Hello! How can I help you?")
            
            elif command_type == 'goodbye':
                return True, self.config.get("responses", {}).get("goodbye", "Goodbye! Have a great day!")
            
            elif command_type == 'help':
                return True, self._get_help_text()
            
            else:
                return False, "Command type not implemented"
                
        except Exception as e:
            logging.error(f"Error executing command {command_type}: {e}")
            return False, f"Error executing command: {e}"
    
    def _handle_unknown_command(self, command_text):
        """Handle commands that don't match any pattern"""
        # Try some fuzzy matching for common commands
        if any(word in command_text for word in ['hello', 'hi', 'hey']):
            return True, self.config.get("responses", {}).get("greeting", "Hello! How can I help you?")
        
        if any(word in command_text for word in ['bye', 'goodbye', 'exit']):
            return True, self.config.get("responses", {}).get("goodbye", "Goodbye! Have a great day!")
        
        if any(word in command_text for word in ['help', 'assist', 'commands']):
            return True, self._get_help_text()
        
        # Default response for unknown commands
        error_msg = self.config.get("responses", {}).get("error", "I didn't understand that command.")
        suggestions = "\nTry saying things like:\n- 'Open notepad'\n- 'What time is it?'\n- 'Take a screenshot'\n- 'Create a folder called projects'"
        return False, error_msg + suggestions
    
    def _get_help_text(self):
        """Get help text with available commands"""
        help_text = f"I'm {self.config.get('assistant_name', 'Ranjan')}, your AI assistant. Here are some things I can do:\n\n"
        help_text += "📁 File Operations:\n"
        help_text += "- Create/delete files and folders\n"
        help_text += "- List files in directories\n"
        help_text += "- Copy and move files\n\n"
        help_text += "💻 Applications:\n"
        help_text += "- Open/close applications\n"
        help_text += "- Launch programs like notepad, calculator\n\n"
        help_text += "ℹ️ System Information:\n"
        help_text += "- Get system status and hardware info\n"
        help_text += "- Check current time and date\n\n"
        help_text += "🖥️ Screen Operations:\n"
        help_text += "- Take screenshots\n"
        help_text += "- Type text\n\n"
        help_text += "🌐 Web Operations:\n"
        help_text += "- Open websites\n"
        help_text += "- Search the web\n\n"
        help_text += "⚡ Power Management:\n"
        help_text += "- Shutdown, restart, or lock system\n\n"
        help_text += "Just speak naturally! For example:\n"
        help_text += "- 'Hey Ranjan, open notepad'\n"
        help_text += "- 'Create a folder called projects'\n"
        help_text += "- 'What time is it?'\n"
        help_text += "- 'Take a screenshot'"
        
        return help_text
    
    def get_command_history(self, limit=10):
        """Get recent command history"""
        return self.command_history[-limit:] if self.command_history else []
    
    def clear_command_history(self):
        """Clear command history"""
        self.command_history.clear()
        logging.info("Command history cleared")

# Test function for the module
def test_command_processor():
    """Test the command processor functionality"""
    print("Testing Command Processor Module...")
    
    cp = CommandProcessor()
    
    # Test various commands
    test_commands = [
        "hello",
        "what time is it",
        "create a file called test.txt",
        "open notepad",
        "system info",
        "help",
        "unknown command",
    ]
    
    for command in test_commands:
        print(f"\nTesting: '{command}'")
        success, response = cp.process_command(command)
        print(f"Success: {success}")
        print(f"Response: {response}")

if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    test_command_processor()