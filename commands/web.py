import webbrowser
from speech.speaker import talk



def open_youtube():
    talk("Opening YouTube")
    webbrowser.open("https://www.youtube.com")



def open_google():
    talk("Opening Google")
    webbrowser.open("https://www.google.com")

def open_firefox():
    print("Opening Firefox")
    webbrowser.open("https://www.firefox.com")

def search_google(query):
    query = query.strip()
    if not query:
        talk("No search query provided")
        return
    
    talk(f"Searching for {query}")

    search_url = f"https://www.google.com/search?q={query}"

    webbrowser.open(search_url)