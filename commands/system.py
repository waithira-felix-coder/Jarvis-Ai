import os
from speech.speaker import talk



def shutdown_pc():
    talk("Shutting down the computer")
    try:
        os.system("shutdown /s /t 5")
    except Exception as e:
        talk("Failed to shutdown the computer")
        print(f"Error: {e}")



def restart_pc():
    talk("Restarting the computer")
    try:
        os.system("shutdown /r /t 5")
    except Exception as e:
        talk("Failed to restart the computer")
        print(f"Error: {e}")