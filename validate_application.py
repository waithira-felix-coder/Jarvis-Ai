"""
Comprehensive Test Suite for Felix AI Assistant
Tests all components and their integration
"""

import sys
from io import StringIO

def test_imports():
    """Test all imports"""
    print("=" * 60)
    print("TEST 1: Module Imports")
    print("=" * 60)
    try:
        from config.settings import APP_NAME, VOICE_RATE, VOICE_VOLUME, WAKE_WORD
        print("✓ Config settings imported successfully")
        print(f"  - App Name: {APP_NAME}")
        print(f"  - Voice Rate: {VOICE_RATE}")
        print(f"  - Voice Volume: {VOICE_VOLUME}")
        
        from speech.speaker import talk
        print("✓ Speech speaker imported successfully")
        
        from speech.listener import take_command
        print("✓ Speech listener imported successfully")
        
        from brain.intent_engine import process_command
        print("✓ Intent engine imported successfully")
        
        from commands.apps import open_chrome, open_vscode
        print("✓ Apps commands imported successfully")
        
        from commands.system import shutdown_pc, restart_pc
        print("✓ System commands imported successfully")
        
        from commands.web import open_google, open_youtube, search_google
        print("✓ Web commands imported successfully")
        
        print("\n✓ ALL IMPORTS SUCCESSFUL!\n")
        return True
    except Exception as e:
        print(f"✗ Import failed: {e}")
        return False


def test_command_processing():
    """Test command processing"""
    print("=" * 60)
    print("TEST 2: Command Processing")
    print("=" * 60)
    
    from brain.intent_engine import process_command
    
    test_cases = [
        ("hello", "greeting"),
        ("who are you", "identity"),
        ("search for python", "search"),
        ("invalid random command xyz", "unknown"),
    ]
    
    print("Testing command processing pipeline:\n")
    for command, desc in test_cases:
        try:
            print(f"  Command: '{command}' ({desc})")
            process_command(command)
            print("  ✓ Processed successfully\n")
        except Exception as e:
            print(f"  ✗ Processing failed: {e}\n")
            return False
    
    print("✓ ALL COMMAND PROCESSING TESTS PASSED!\n")
    return True


def test_configuration():
    """Test configuration loading"""
    print("=" * 60)
    print("TEST 3: Configuration Validation")
    print("=" * 60)
    
    from config.settings import (
        APP_NAME, VOICE_RATE, VOICE_VOLUME, 
        WAKE_WORD, ENABLE_WAKE_WORD, ENABLE_AI_MODE
    )
    
    print(f"  App Name: {APP_NAME}")
    print(f"  Voice Rate: {VOICE_RATE} WPM")
    print(f"  Voice Volume: {VOICE_VOLUME}")
    print(f"  Wake Word: '{WAKE_WORD}'")
    print(f"  Wake Word Enabled: {ENABLE_WAKE_WORD}")
    print(f"  AI Mode Enabled: {ENABLE_AI_MODE}")
    print()
    
    # Validation
    assert isinstance(VOICE_RATE, int), "Voice rate should be integer"
    assert 0 <= VOICE_VOLUME <= 1.0, "Voice volume should be 0-1.0"
    assert isinstance(ENABLE_WAKE_WORD, bool), "Enable wake word should be bool"
    assert isinstance(ENABLE_AI_MODE, bool), "Enable AI mode should be bool"
    
    print("✓ ALL CONFIGURATION TESTS PASSED!\n")
    return True


def test_dependencies():
    """Test required dependencies"""
    print("=" * 60)
    print("TEST 4: Dependency Verification")
    print("=" * 60)
    
    dependencies = [
        ("speech_recognition", "SpeechRecognition"),
        ("pyttsx3", "pyttsx3"),
        ("webbrowser", "webbrowser (built-in)"),
        ("os", "os (built-in)"),
        ("subprocess", "subprocess (built-in)"),
        ("shutil", "shutil (built-in)"),
    ]
    
    all_ok = True
    for module_name, display_name in dependencies:
        try:
            __import__(module_name)
            print(f"  ✓ {display_name}: OK")
        except ImportError:
            print(f"  ✗ {display_name}: MISSING")
            all_ok = False
    
    print()
    if all_ok:
        print("✓ ALL DEPENDENCIES INSTALLED!\n")
    else:
        print("✗ SOME DEPENDENCIES ARE MISSING!\n")
    
    return all_ok


def main():
    """Run all tests"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " FELIX AI ASSISTANT - VALIDATION TEST SUITE ".center(58) + "║")
    print("╚" + "=" * 58 + "╝")
    print()
    
    results = []
    
    results.append(("Module Imports", test_imports()))
    results.append(("Configuration", test_configuration()))
    results.append(("Dependencies", test_dependencies()))
    results.append(("Command Processing", test_command_processing()))
    
    # Summary
    print("=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASSED" if result else "✗ FAILED"
        print(f"  {test_name}: {status}")
    
    print()
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n" + "=" * 60)
        print("✓ ALL TESTS PASSED - APPLICATION IS READY TO USE!")
        print("=" * 60)
        return 0
    else:
        print("\n" + "=" * 60)
        print("✗ SOME TESTS FAILED - PLEASE REVIEW ABOVE")
        print("=" * 60)
        return 1


if __name__ == "__main__":
    sys.exit(main())
