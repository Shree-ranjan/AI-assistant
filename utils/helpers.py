"""
Utility Helper Functions for Ranjan AI Assistant
Common utility functions used across modules
"""

import os
import sys
import json
import logging
import subprocess
import platform
from pathlib import Path
from datetime import datetime

def ensure_directory_exists(directory_path):
    """
    Ensure a directory exists, create if it doesn't
    
    Args:
        directory_path: Path to directory
        
    Returns:
        bool: True if directory exists or was created
    """
    try:
        Path(directory_path).mkdir(parents=True, exist_ok=True)
        return True
    except Exception as e:
        logging.error(f"Error creating directory {directory_path}: {e}")
        return False

def load_json_file(file_path, default_value=None):
    """
    Load JSON file with error handling
    
    Args:
        file_path: Path to JSON file
        default_value: Default value if file not found or invalid
        
    Returns:
        dict: Loaded JSON data or default value
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        logging.warning(f"JSON file not found: {file_path}")
        return default_value or {}
    except json.JSONDecodeError as e:
        logging.error(f"Invalid JSON in file {file_path}: {e}")
        return default_value or {}
    except Exception as e:
        logging.error(f"Error loading JSON file {file_path}: {e}")
        return default_value or {}

def save_json_file(file_path, data):
    """
    Save data to JSON file with error handling
    
    Args:
        file_path: Path to JSON file
        data: Data to save
        
    Returns:
        bool: True if saved successfully
    """
    try:
        # Ensure directory exists
        ensure_directory_exists(Path(file_path).parent)
        
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        logging.error(f"Error saving JSON file {file_path}: {e}")
        return False

def get_system_info():
    """
    Get comprehensive system information
    
    Returns:
        dict: System information
    """
    try:
        info = {
            'platform': platform.system(),
            'platform_release': platform.release(),
            'platform_version': platform.version(),
            'architecture': platform.machine(),
            'hostname': platform.node(),
            'processor': platform.processor(),
            'python_version': platform.python_version(),
            'current_directory': os.getcwd(),
            'user_home': os.path.expanduser('~'),
            'timestamp': datetime.now().isoformat()
        }
        return info
    except Exception as e:
        logging.error(f"Error getting system info: {e}")
        return {}

def is_admin():
    """
    Check if the current process has administrator privileges
    
    Returns:
        bool: True if running as admin
    """
    try:
        if platform.system() == 'Windows':
            import ctypes
            return ctypes.windll.shell32.IsUserAnAdmin()
        else:
            return os.geteuid() == 0
    except Exception as e:
        logging.error(f"Error checking admin privileges: {e}")
        return False

def run_command_safely(command, shell=True, timeout=30):
    """
    Run a system command safely with timeout
    
    Args:
        command: Command to run
        shell: Whether to use shell
        timeout: Timeout in seconds
        
    Returns:
        tuple: (success, output, error)
    """
    try:
        result = subprocess.run(
            command,
            shell=shell,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        
        success = result.returncode == 0
        output = result.stdout.strip()
        error = result.stderr.strip()
        
        return success, output, error
        
    except subprocess.TimeoutExpired:
        return False, "", "Command timed out"
    except Exception as e:
        return False, "", str(e)

def format_file_size(size_bytes):
    """
    Format file size in human readable format
    
    Args:
        size_bytes: Size in bytes
        
    Returns:
        str: Formatted size string
    """
    try:
        if size_bytes == 0:
            return "0 B"
        
        size_names = ["B", "KB", "MB", "GB", "TB"]
        i = 0
        while size_bytes >= 1024 and i < len(size_names) - 1:
            size_bytes /= 1024.0
            i += 1
        
        return f"{size_bytes:.1f} {size_names[i]}"
    except Exception as e:
        return "Unknown"

def sanitize_filename(filename):
    """
    Sanitize filename for safe file operations
    
    Args:
        filename: Original filename
        
    Returns:
        str: Sanitized filename
    """
    try:
        # Remove invalid characters
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '_')
        
        # Remove leading/trailing spaces and dots
        filename = filename.strip(' .')
        
        # Limit length
        if len(filename) > 255:
            name, ext = os.path.splitext(filename)
            filename = name[:255-len(ext)] + ext
        
        return filename or "unnamed"
        
    except Exception as e:
        logging.error(f"Error sanitizing filename: {e}")
        return "unnamed"

def get_available_ports(start_port=8000, count=10):
    """
    Get available network ports
    
    Args:
        start_port: Starting port number
        count: Number of ports to check
        
    Returns:
        list: Available port numbers
    """
    import socket
    available_ports = []
    
    for port in range(start_port, start_port + count):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex(('localhost', port))
            sock.close()
            
            if result != 0:  # Port is available
                available_ports.append(port)
                
        except Exception:
            continue
    
    return available_ports

def parse_command_line_args():
    """
    Parse common command line arguments
    
    Returns:
        dict: Parsed arguments
    """
    args = {
        'console_mode': '--console' in sys.argv,
        'debug': '--debug' in sys.argv or '-d' in sys.argv,
        'verbose': '--verbose' in sys.argv or '-v' in sys.argv,
        'config_file': None,
        'log_level': 'INFO'
    }
    
    # Parse config file argument
    for i, arg in enumerate(sys.argv):
        if arg in ['--config', '-c'] and i + 1 < len(sys.argv):
            args['config_file'] = sys.argv[i + 1]
        elif arg.startswith('--config='):
            args['config_file'] = arg.split('=', 1)[1]
    
    # Set log level based on flags
    if args['debug']:
        args['log_level'] = 'DEBUG'
    elif args['verbose']:
        args['log_level'] = 'INFO'
    else:
        args['log_level'] = 'WARNING'
    
    return args

def setup_logging(log_level='INFO', log_file=None):
    """
    Setup logging configuration
    
    Args:
        log_level: Logging level
        log_file: Optional log file path
    """
    handlers = [logging.StreamHandler(sys.stdout)]
    
    if log_file:
        ensure_directory_exists(Path(log_file).parent)
        handlers.append(logging.FileHandler(log_file))
    
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=handlers
    )

def validate_config(config, required_keys=None):
    """
    Validate configuration dictionary
    
    Args:
        config: Configuration dictionary
        required_keys: List of required keys
        
    Returns:
        tuple: (is_valid, missing_keys)
    """
    if not isinstance(config, dict):
        return False, ["Config must be a dictionary"]
    
    if not required_keys:
        return True, []
    
    missing_keys = []
    for key in required_keys:
        if key not in config:
            missing_keys.append(key)
    
    return len(missing_keys) == 0, missing_keys

def time_function(func):
    """
    Decorator to time function execution
    
    Args:
        func: Function to time
        
    Returns:
        Wrapped function
    """
    def wrapper(*args, **kwargs):
        start_time = datetime.now()
        try:
            result = func(*args, **kwargs)
            execution_time = (datetime.now() - start_time).total_seconds()
            logging.debug(f"Function {func.__name__} took {execution_time:.3f} seconds")
            return result
        except Exception as e:
            execution_time = (datetime.now() - start_time).total_seconds()
            logging.error(f"Function {func.__name__} failed after {execution_time:.3f} seconds: {e}")
            raise
    
    return wrapper

def retry_on_failure(max_retries=3, delay=1):
    """
    Decorator to retry function on failure
    
    Args:
        max_retries: Maximum number of retries
        delay: Delay between retries in seconds
        
    Returns:
        Decorator function
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            import time
            
            last_exception = None
            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_retries:
                        logging.warning(f"Attempt {attempt + 1} failed for {func.__name__}: {e}. Retrying in {delay} seconds...")
                        time.sleep(delay)
                    else:
                        logging.error(f"All {max_retries + 1} attempts failed for {func.__name__}: {e}")
            
            raise last_exception
        
        return wrapper
    return decorator

# Test functions
def test_helpers():
    """Test the helper functions"""
    print("Testing helper functions...")
    
    # Test system info
    print("System Info:")
    info = get_system_info()
    for key, value in info.items():
        print(f"  {key}: {value}")
    
    # Test file size formatting
    print(f"\nFile size formatting:")
    print(f"  1024 bytes = {format_file_size(1024)}")
    print(f"  1048576 bytes = {format_file_size(1048576)}")
    
    # Test filename sanitization
    print(f"\nFilename sanitization:")
    test_filename = "test<>file:|name?.txt"
    print(f"  '{test_filename}' -> '{sanitize_filename(test_filename)}'")
    
    # Test admin check
    print(f"\nAdmin privileges: {is_admin()}")
    
    # Test command line args
    print(f"\nCommand line args: {parse_command_line_args()}")

if __name__ == "__main__":
    test_helpers()