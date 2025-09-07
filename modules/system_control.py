"""
System Control Module for Ranjan AI Assistant
Handles laptop control functions including files, applications, and system operations
"""

import os
import sys
import subprocess
import psutil
import json
import logging
import time
from datetime import datetime
from pathlib import Path
import shutil
import webbrowser
import keyboard
import mouse
from PIL import ImageGrab
import cv2
import numpy as np

class SystemControl:
    def __init__(self):
        """Initialize system control module"""
        self.screenshots_dir = Path("screenshots")
        self.screenshots_dir.mkdir(exist_ok=True)
        logging.info("System Control initialized successfully")
    
    # File and Directory Operations
    def create_file(self, file_path, content=""):
        """Create a new file with optional content"""
        try:
            file_path = Path(file_path)
            file_path.parent.mkdir(parents=True, exist_ok=True)
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            logging.info(f"File created: {file_path}")
            return True, f"File created successfully: {file_path}"
        except Exception as e:
            logging.error(f"Error creating file: {e}")
            return False, f"Error creating file: {e}"
    
    def create_folder(self, folder_path):
        """Create a new folder"""
        try:
            folder_path = Path(folder_path)
            folder_path.mkdir(parents=True, exist_ok=True)
            logging.info(f"Folder created: {folder_path}")
            return True, f"Folder created successfully: {folder_path}"
        except Exception as e:
            logging.error(f"Error creating folder: {e}")
            return False, f"Error creating folder: {e}"
    
    def delete_file(self, file_path):
        """Delete a file"""
        try:
            file_path = Path(file_path)
            if file_path.exists():
                file_path.unlink()
                logging.info(f"File deleted: {file_path}")
                return True, f"File deleted successfully: {file_path}"
            else:
                return False, f"File not found: {file_path}"
        except Exception as e:
            logging.error(f"Error deleting file: {e}")
            return False, f"Error deleting file: {e}"
    
    def delete_folder(self, folder_path):
        """Delete a folder and its contents"""
        try:
            folder_path = Path(folder_path)
            if folder_path.exists():
                shutil.rmtree(folder_path)
                logging.info(f"Folder deleted: {folder_path}")
                return True, f"Folder deleted successfully: {folder_path}"
            else:
                return False, f"Folder not found: {folder_path}"
        except Exception as e:
            logging.error(f"Error deleting folder: {e}")
            return False, f"Error deleting folder: {e}"
    
    def list_files(self, directory_path, pattern="*"):
        """List files in a directory"""
        try:
            directory_path = Path(directory_path)
            if directory_path.exists():
                files = list(directory_path.glob(pattern))
                file_list = [str(f) for f in files if f.is_file()]
                logging.info(f"Listed {len(file_list)} files in {directory_path}")
                return True, file_list
            else:
                return False, f"Directory not found: {directory_path}"
        except Exception as e:
            logging.error(f"Error listing files: {e}")
            return False, f"Error listing files: {e}"
    
    def copy_file(self, source, destination):
        """Copy a file"""
        try:
            shutil.copy2(source, destination)
            logging.info(f"File copied from {source} to {destination}")
            return True, f"File copied successfully to {destination}"
        except Exception as e:
            logging.error(f"Error copying file: {e}")
            return False, f"Error copying file: {e}"
    
    def move_file(self, source, destination):
        """Move a file"""
        try:
            shutil.move(source, destination)
            logging.info(f"File moved from {source} to {destination}")
            return True, f"File moved successfully to {destination}"
        except Exception as e:
            logging.error(f"Error moving file: {e}")
            return False, f"Error moving file: {e}"
    
    # Application Control
    def open_application(self, app_name):
        """Open an application"""
        try:
            # Common applications mapping
            apps = {
                'notepad': 'notepad.exe',
                'calculator': 'calc.exe',
                'paint': 'mspaint.exe',
                'chrome': 'chrome.exe',
                'firefox': 'firefox.exe',
                'edge': 'msedge.exe',
                'explorer': 'explorer.exe',
                'cmd': 'cmd.exe',
                'powershell': 'powershell.exe',
                'task manager': 'taskmgr.exe',
                'control panel': 'control.exe',
                'settings': 'ms-settings:',
                'word': 'winword.exe',
                'excel': 'excel.exe',
                'powerpoint': 'powerpnt.exe',
                'outlook': 'outlook.exe'
            }
            
            app_name = app_name.lower().strip()
            
            if app_name in apps:
                if app_name == 'settings':
                    os.system(f'start {apps[app_name]}')
                else:
                    subprocess.Popen(apps[app_name], shell=True)
                logging.info(f"Application opened: {app_name}")
                return True, f"Application {app_name} opened successfully"
            else:
                # Try to open by direct name
                subprocess.Popen(app_name, shell=True)
                logging.info(f"Application opened: {app_name}")
                return True, f"Application {app_name} opened successfully"
                
        except Exception as e:
            logging.error(f"Error opening application {app_name}: {e}")
            return False, f"Error opening application {app_name}: {e}"
    
    def close_application(self, app_name):
        """Close an application by name"""
        try:
            # Kill processes by name
            for proc in psutil.process_iter(['pid', 'name']):
                try:
                    if app_name.lower() in proc.info['name'].lower():
                        proc.terminate()
                        logging.info(f"Application closed: {app_name}")
                        return True, f"Application {app_name} closed successfully"
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            
            return False, f"Application {app_name} not found or already closed"
            
        except Exception as e:
            logging.error(f"Error closing application {app_name}: {e}")
            return False, f"Error closing application {app_name}: {e}"
    
    def get_running_applications(self):
        """Get list of running applications"""
        try:
            apps = []
            for proc in psutil.process_iter(['pid', 'name', 'memory_info']):
                try:
                    apps.append({
                        'name': proc.info['name'],
                        'pid': proc.info['pid'],
                        'memory': proc.info['memory_info'].rss / (1024 * 1024)  # MB
                    })
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            
            logging.info(f"Retrieved {len(apps)} running applications")
            return True, apps
            
        except Exception as e:
            logging.error(f"Error getting running applications: {e}")
            return False, f"Error getting running applications: {e}"
    
    # System Information
    def get_system_info(self):
        """Get comprehensive system information"""
        try:
            info = {
                'system': {
                    'platform': sys.platform,
                    'os': os.name,
                    'machine': os.uname().machine if hasattr(os, 'uname') else 'Unknown'
                },
                'cpu': {
                    'count': psutil.cpu_count(),
                    'usage': psutil.cpu_percent(interval=1),
                    'frequency': psutil.cpu_freq()._asdict() if psutil.cpu_freq() else {}
                },
                'memory': {
                    'total': psutil.virtual_memory().total / (1024**3),  # GB
                    'available': psutil.virtual_memory().available / (1024**3),  # GB
                    'percent': psutil.virtual_memory().percent
                },
                'disk': {
                    'total': psutil.disk_usage('/').total / (1024**3),  # GB
                    'used': psutil.disk_usage('/').used / (1024**3),  # GB
                    'free': psutil.disk_usage('/').free / (1024**3),  # GB
                    'percent': psutil.disk_usage('/').percent
                },
                'network': {
                    'connections': len(psutil.net_connections()),
                    'bytes_sent': psutil.net_io_counters().bytes_sent / (1024**2),  # MB
                    'bytes_recv': psutil.net_io_counters().bytes_recv / (1024**2)  # MB
                }
            }
            
            logging.info("System information retrieved")
            return True, info
            
        except Exception as e:
            logging.error(f"Error getting system info: {e}")
            return False, f"Error getting system info: {e}"
    
    def get_current_time(self):
        """Get current date and time"""
        try:
            now = datetime.now()
            time_info = {
                'datetime': now.strftime("%Y-%m-%d %H:%M:%S"),
                'date': now.strftime("%Y-%m-%d"),
                'time': now.strftime("%H:%M:%S"),
                'day': now.strftime("%A"),
                'month': now.strftime("%B")
            }
            logging.info("Current time retrieved")
            return True, time_info
        except Exception as e:
            logging.error(f"Error getting current time: {e}")
            return False, f"Error getting current time: {e}"
    
    # Screen and Input Control
    def take_screenshot(self, filename=None):
        """Take a screenshot"""
        try:
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"screenshot_{timestamp}.png"
            
            filepath = self.screenshots_dir / filename
            screenshot = ImageGrab.grab()
            screenshot.save(filepath)
            
            logging.info(f"Screenshot saved: {filepath}")
            return True, f"Screenshot saved: {filepath}"
            
        except Exception as e:
            logging.error(f"Error taking screenshot: {e}")
            return False, f"Error taking screenshot: {e}"
    
    def type_text(self, text):
        """Type text using keyboard automation"""
        try:
            keyboard.write(text)
            logging.info(f"Text typed: {text}")
            return True, f"Text typed successfully"
        except Exception as e:
            logging.error(f"Error typing text: {e}")
            return False, f"Error typing text: {e}"
    
    def press_key(self, key):
        """Press a specific key"""
        try:
            keyboard.press_and_release(key)
            logging.info(f"Key pressed: {key}")
            return True, f"Key {key} pressed successfully"
        except Exception as e:
            logging.error(f"Error pressing key: {e}")
            return False, f"Error pressing key: {e}"
    
    def click_mouse(self, x=None, y=None, button='left'):
        """Click mouse at coordinates or current position"""
        try:
            if x is not None and y is not None:
                mouse.move(x, y)
            mouse.click(button)
            logging.info(f"Mouse clicked at ({x}, {y}) with {button} button")
            return True, f"Mouse clicked successfully"
        except Exception as e:
            logging.error(f"Error clicking mouse: {e}")
            return False, f"Error clicking mouse: {e}"
    
    # Web and URL Operations
    def open_website(self, url):
        """Open a website in default browser"""
        try:
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            webbrowser.open(url)
            logging.info(f"Website opened: {url}")
            return True, f"Website opened: {url}"
        except Exception as e:
            logging.error(f"Error opening website: {e}")
            return False, f"Error opening website: {e}"
    
    def search_web(self, query):
        """Search the web using default search engine"""
        try:
            search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(search_url)
            logging.info(f"Web search: {query}")
            return True, f"Web search opened for: {query}"
        except Exception as e:
            logging.error(f"Error searching web: {e}")
            return False, f"Error searching web: {e}"
    
    # Power Management
    def shutdown_system(self, delay=0):
        """Shutdown the system"""
        try:
            if delay > 0:
                os.system(f'shutdown /s /t {delay}')
                return True, f"System will shutdown in {delay} seconds"
            else:
                os.system('shutdown /s /t 0')
                return True, "System shutting down now"
        except Exception as e:
            logging.error(f"Error shutting down system: {e}")
            return False, f"Error shutting down system: {e}"
    
    def restart_system(self, delay=0):
        """Restart the system"""
        try:
            if delay > 0:
                os.system(f'shutdown /r /t {delay}')
                return True, f"System will restart in {delay} seconds"
            else:
                os.system('shutdown /r /t 0')
                return True, "System restarting now"
        except Exception as e:
            logging.error(f"Error restarting system: {e}")
            return False, f"Error restarting system: {e}"
    
    def lock_system(self):
        """Lock the system"""
        try:
            os.system('rundll32.exe user32.dll,LockWorkStation')
            logging.info("System locked")
            return True, "System locked successfully"
        except Exception as e:
            logging.error(f"Error locking system: {e}")
            return False, f"Error locking system: {e}"

# Test function for the module
def test_system_control():
    """Test the system control functionality"""
    print("Testing System Control Module...")
    
    sc = SystemControl()
    
    # Test system info
    print("Getting system information...")
    success, info = sc.get_system_info()
    if success:
        print(f"CPU Usage: {info['cpu']['usage']}%")
        print(f"Memory Usage: {info['memory']['percent']}%")
    
    # Test current time
    print("\nGetting current time...")
    success, time_info = sc.get_current_time()
    if success:
        print(f"Current time: {time_info['datetime']}")
    
    # Test file operations
    print("\nTesting file operations...")
    test_file = "test_file.txt"
    success, msg = sc.create_file(test_file, "This is a test file.")
    print(f"Create file: {msg}")
    
    if success:
        success, msg = sc.delete_file(test_file)
        print(f"Delete file: {msg}")

if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    test_system_control()