from commands.apps import open_chrome
from commands.apps import open_vscode

from commands.system import shutdown_pc
from commands.system import restart_pc

from commands.web import open_google
from commands.web import open_youtube
from commands.web import search_google

from speech.speaker import talk



def process_command(command):
    
    if not command:
        return

    command = command.strip().lower()

    if "open chrome" in command:
        open_chrome()

    elif "open code" in command:
        open_vscode()

    elif "open youtube" in command:
        open_youtube()

    elif "open google" in command:
        open_google()
    
    elif "open firefox" in command:
        open_firefox()

    elif "resize screen" in command:
        minimize_screen()

    elif "search for" in command:
        query = command.replace("search for", "").strip()
        if query:
            search_google(query)
        else:
            talk("Please specify what you want to search for")

    elif "shutdown computer" in command:
        shutdown_pc()

    elif "restart computer" in command:
        restart_pc()

    elif "hello" in command:
        talk("Hello Felix")

    elif "who are you" in command:
        talk("I am your desktop voice assistant")

    elif "exit" in command:
        talk("Goodbye")
        exit()

    else:
        talk("I did not understand the command")