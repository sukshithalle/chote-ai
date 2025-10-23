from src.core.voice_engine import speak
from src.core.listener import listen_text_mode as listen
from src.core.nlp_brain import process_command

if __name__ == "__main__":
    speak("Hello! Chote AI is now running in quiet mode.")
    while True:
        query = listen()
        if not query:
            continue
        result = process_command(query)
        if result == "exit":
            break
