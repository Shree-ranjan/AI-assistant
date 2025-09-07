"""
Test Runner for Ranjan AI Assistant
Runs comprehensive tests for all modules
"""

import sys
import logging
import traceback
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def test_module(module_name, test_function):
    """Test a specific module"""
    print(f"\n{'='*50}")
    print(f"Testing {module_name}")
    print(f"{'='*50}")
    
    try:
        test_function()
        print(f"✅ {module_name} test PASSED")
        return True
    except Exception as e:
        print(f"❌ {module_name} test FAILED: {e}")
        print(f"Error details: {traceback.format_exc()}")
        return False

def run_all_tests():
    """Run all module tests"""
    print("🤖 Ranjan AI Assistant - Test Suite")
    print("Starting comprehensive module testing...")
    
    test_results = {}
    
    # Test Text-to-Speech
    def test_tts():
        from modules.text_to_speech import test_text_to_speech
        test_text_to_speech()
    
    test_results['Text-to-Speech'] = test_module('Text-to-Speech', test_tts)
    
    # Test Voice Recognition (basic check only - requires mic)
    def test_voice_recognition():
        from modules.voice_recognition import VoiceRecognition
        vr = VoiceRecognition()
        print(f"Microphone available: {vr.is_microphone_available()}")
        mics = vr.get_available_microphones()
        print(f"Available microphones: {len(mics)}")
        for i, mic in enumerate(mics[:3]):  # Show first 3
            print(f"  {i}: {mic}")
    
    test_results['Voice Recognition'] = test_module('Voice Recognition', test_voice_recognition)
    
    # Test System Control
    def test_system_control():
        from modules.system_control import test_system_control
        test_system_control()
    
    test_results['System Control'] = test_module('System Control', test_system_control)
    
    # Test Command Processor
    def test_command_processor():
        from modules.command_processor import test_command_processor
        test_command_processor()
    
    test_results['Command Processor'] = test_module('Command Processor', test_command_processor)
    
    # Test Wake Word Detector (basic initialization only)
    def test_wake_word():
        from modules.wake_word import WakeWordDetector
        detector = WakeWordDetector()
        print(f"Wake word: {detector.wake_word}")
        print(f"Microphone working: {detector.is_microphone_working()}")
        stats = detector.get_detection_stats()
        print(f"Detection stats: {stats}")
    
    test_results['Wake Word Detector'] = test_module('Wake Word Detector', test_wake_word)
    
    # Test Utilities
    def test_utilities():
        from utils.helpers import test_helpers
        test_helpers()
    
    test_results['Utilities'] = test_module('Utilities', test_utilities)
    
    # Test GUI (initialization only)
    def test_gui():
        print("Testing GUI initialization...")
        from gui.interface import AssistantGUI
        # Just test that we can import and create (don't run mainloop)
        app = AssistantGUI()
        print("GUI initialized successfully")
        app.root.destroy()  # Clean up
    
    test_results['GUI'] = test_module('GUI', test_gui)
    
    # Test Main Application (initialization only)
    def test_main_app():
        print("Testing main application initialization...")
        from main import RanjanAssistant
        # Create assistant but don't start GUI
        assistant = RanjanAssistant()
        print("Main application initialized successfully")
        status = assistant.get_status()
        print(f"Assistant status: {status}")
        assistant.shutdown()
    
    test_results['Main Application'] = test_module('Main Application', test_main_app)
    
    # Print final results
    print(f"\n{'='*60}")
    print("TEST RESULTS SUMMARY")
    print(f"{'='*60}")
    
    passed = 0
    total = len(test_results)
    
    for module, result in test_results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{module:<20}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed ({(passed/total)*100:.1f}%)")
    
    if passed == total:
        print("🎉 All tests passed! Ranjan is ready to run.")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    
    return passed == total

def test_basic_functionality():
    """Test basic functionality without requiring full setup"""
    print("🔧 Basic Functionality Test")
    print("Testing core components without GUI or voice...")
    
    try:
        # Test imports
        print("Testing imports...")
        from modules.text_to_speech import TextToSpeech
        from modules.system_control import SystemControl
        from modules.command_processor import CommandProcessor
        print("✅ All imports successful")
        
        # Test TTS
        print("Testing text-to-speech...")
        tts = TextToSpeech()
        tts.speak("Basic test successful", block=True)
        print("✅ Text-to-speech working")
        
        # Test system control
        print("Testing system control...")
        sc = SystemControl()
        success, info = sc.get_system_info()
        if success:
            print(f"✅ System info retrieved: CPU {info['cpu']['usage']}%, Memory {info['memory']['percent']}%")
        else:
            print("❌ System info failed")
        
        # Test command processor
        print("Testing command processor...")
        cp = CommandProcessor()
        success, response = cp.process_command("what time is it")
        if success:
            print(f"✅ Command processed: {response}")
        else:
            print(f"❌ Command failed: {response}")
        
        print("\n🎉 Basic functionality test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        print(f"Error details: {traceback.format_exc()}")
        return False

if __name__ == "__main__":
    # Setup logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    # Parse command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == '--basic':
            success = test_basic_functionality()
        elif sys.argv[1] == '--help':
            print("Ranjan AI Assistant Test Runner")
            print("Usage:")
            print("  python test_runner.py          - Run all tests")
            print("  python test_runner.py --basic  - Run basic functionality test")
            print("  python test_runner.py --help   - Show this help")
            sys.exit(0)
        else:
            print(f"Unknown argument: {sys.argv[1]}")
            print("Use --help for usage information")
            sys.exit(1)
    else:
        success = run_all_tests()
    
    sys.exit(0 if success else 1)