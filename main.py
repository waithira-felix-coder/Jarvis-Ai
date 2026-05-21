from speech.listener import take_command
from speech.speaker import talk

from brain.intent_engine import process_command

from config.settings import APP_NAME
import time


def startup():
    talk(f"{APP_NAME} initialized successfully")
    print(f"\n{'='*60}")
    print(f"Felix AI Assistant - Voice Control System")
    print(f"{'='*60}")
    print(f"\nChoose mode:")
    print(f"  1. LIVE MODE - Use microphone for voice commands (default)")
    print(f"  2. DEMO MODE - Test with text input (no microphone needed)")
    print(f"\nEnter choice [1 or 2, default: 1]:")
    print(f"{'='*60}\n")
    
    return select_mode()


def select_mode():
    """Let user choose between live and demo mode"""
    try:
        choice = input("Enter mode (1=Live, 2=Demo) [default: 1]: ").strip()
        
        if choice == "2":
            return "demo"
        else:
            return "live"
    except Exception:
        return "live"


def demo_mode():
    """Demo mode - accept text input instead of voice"""
    print(f"\n{'='*60}")
    print("DEMO MODE - Text Input")
    print(f"{'='*60}")
    print("Type commands instead of speaking")
    print("Examples: 'hello', 'who are you', 'search for python'")
    print("Type 'exit' to quit")
    print(f"{'='*60}\n")
    
    demo_loop()


def demo_loop():
    """Process text commands in demo mode"""
    while True:
        try:
            command = input("You: ").strip().lower()
            
            if not command:
                print("(Please enter a command)\n")
                continue
            
            if command == "exit":
                talk("Goodbye")
                print("\nShutting down...\n")
                break
            
            print()
            process_command(command)
            print()
            
        except KeyboardInterrupt:
            print("\n\nInterrupt received. Shutting down...")
            talk("Goodbye")
            break
        except Exception as e:
            print(f"Error: {e}")
            print("Please try again.\n")


def live_mode():
    """Live mode - use microphone for voice input"""
    print(f"\n{'='*60}")
    print("LIVE MODE - Voice Input")
    print(f"{'='*60}")
    print("Speak your command clearly into the microphone")
    print("Examples: 'open chrome', 'search for python', 'who are you'")
    print("Say 'exit' to quit")
    print(f"{'='*60}\n")
    
    main_loop()


def main_loop():
    """Main listening loop for live voice mode"""
    retry_count = 0
    max_consecutive_errors = 5
    
    while True:
        try:
            command = take_command()

            if command:
                retry_count = 0
                
                if command.lower() == "exit":
                    talk("Goodbye")
                    print("\nShutting down...\n")
                    break
                
                process_command(command)
            else:
                retry_count += 1
                print(f"(No command received - retry {retry_count}/{max_consecutive_errors})\n")
                
                if retry_count >= max_consecutive_errors:
                    print(f"\nMaximum retries ({max_consecutive_errors}) reached.")
                    print("Possible issues:")
                    print("  - Microphone not detected or not working")
                    print("  - No internet connection (needed for Google Speech API)")
                    print("  - Loud background noise")
                    print("\nSwitching to DEMO MODE...\n")
                    print(f"{'='*60}\n")
                    demo_loop()
                    break
                
                time.sleep(0.5)

        except KeyboardInterrupt:
            print("\n\nInterrupt received. Shutting down...")
            talk("Goodbye")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")
            retry_count += 1
            
            if retry_count >= max_consecutive_errors:
                print(f"\nToo many errors. Switching to DEMO MODE...\n")
                print(f"{'='*60}\n")
                demo_loop()
                break
            
            print("Resuming listening...\n")
            time.sleep(1)


if __name__ == "__main__":
    mode = startup()
    
    if mode == "demo":
        demo_mode()
    else:
        live_mode()