import pyttsx3

from config.settings import VOICE_RATE
from config.settings import VOICE_VOLUME

engine = pyttsx3.init()

engine.setProperty('rate', VOICE_RATE)
engine.setProperty('volume', VOICE_VOLUME)

voices = engine.getProperty('voices')
if voices:
    engine.setProperty('voice', voices[0].id)



def talk(text):
    print(f"Assistant: {text}")
    
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Error speaking text: {e}")