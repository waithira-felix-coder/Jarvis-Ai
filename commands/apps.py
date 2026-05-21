import os
import subprocess
import shutil
from speech.speaker import talk


def open_chrome():
    talk("Opening Chrome")
    try:
        # Try to find Chrome in common locations or PATH
        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        ]
        
        chrome_path = None
        for path in chrome_paths:
            if os.path.exists(path):
                chrome_path = path
                break
        
        if not chrome_path:
            chrome_path = shutil.which("chrome")
        
        if chrome_path:
            os.startfile(chrome_path)
        else:
            talk("Chrome not found on this system")
            print("Error: Chrome not found")
    except Exception as e:
        talk("Failed to open Chrome")
        print(f"Error opening Chrome: {e}")



def open_vscode():
    talk("Opening Visual Studio Code")
    try:
        # Try common VS Code installation paths
        vscode_paths = [
            r"C:\Program Files\Microsoft VS Code\Code.exe",
            r"C:\Program Files (x86)\Microsoft VS Code\Code.exe",
        ]
        
        vscode_path = None
        for path in vscode_paths:
            if os.path.exists(path):
                vscode_path = path
                break
        
        if not vscode_path:
            vscode_path = shutil.which("code")
        
        if vscode_path:
            os.startfile(vscode_path)
        else:
            talk("Visual Studio Code not found on this system")
            print("Error: VS Code not found")
    except Exception as e:
        talk("Failed to open Visual Studio Code")
        print(f"Error opening VS Code: {e}")