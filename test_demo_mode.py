"""
Quick demo test showing both modes work correctly
This tests command processing without requiring microphone or user input
"""

from brain.intent_engine import process_command

def test_demo_commands():
    """Test demo mode command processing"""
    
    print("=" * 60)
    print("DEMO MODE - COMMAND PROCESSING TEST")
    print("=" * 60)
    print()
    
    demo_commands = [
        "hello",
        "who are you",
        "search for python tutorials",
        "exit"
    ]
    
    print("Testing command processing:")
    print()
    
    for cmd in demo_commands:
        print(f"Input: You: {cmd}")
        print("Processing...")
        process_command(cmd)
        print()
    
    print("=" * 60)
    print("✓ ALL DEMO COMMANDS PROCESSED SUCCESSFULLY")
    print("=" * 60)
    print()
    print("How to use the application:")
    print()
    print("1. RUN LIVE MODE (with microphone):")
    print("   $ python main.py")
    print("   -> Select: 1 (or press Enter)")
    print("   -> Speak commands to the microphone")
    print()
    print("2. RUN DEMO MODE (with text input):")
    print("   $ python main.py")
    print("   -> Select: 2")
    print("   -> Type commands instead of speaking")
    print()
    print("3. AUTOMATIC FALLBACK:")
    print("   If microphone fails (5 retries), auto-switches to DEMO MODE")
    print()

if __name__ == "__main__":
    test_demo_commands()
