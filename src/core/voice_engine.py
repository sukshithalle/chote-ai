import pyttsx3

def speak(text):
    """Convert text to speech."""
    engine = pyttsx3.init()
    engine.setProperty('rate', 180)      # Speed %
    engine.setProperty('volume', 1.0)    # Max volume
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id) # Choose a voice, 0 for male, 1 for female
    print(f"Chote: {text}")
    engine.say(text)
    engine.runAndWait()
