import datetime
import webbrowser
import os
import requests
import pyjokes
from src.core.voice_engine import speak
from src.core.memory import remember, recall


def process_command(query):
    """Brain: handles basic logic and system commands"""

    # tell time
    if "time" in query:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}")

    # store name
    elif "my name is" in query:
        name = query.replace("my name is", "").strip()
        remember("user_name", name)
        speak(f"Nice to meet you, {name}!")

    # recall name
    elif "what's my name" in query or "what is my name" in query:
        name = recall("user_name")
        if name:
            speak(f"Your name is {name}.")
        else:
            speak("I don’t know yet. Please tell me your name.")

    # open web or apps
    elif "open youtube" in query:
        speak("Opening YouTube for you.")
        webbrowser.open("https://www.youtube.com")

    elif "open spotify" in query:
        speak("Opening Spotify.")
        webbrowser.open("https://open.spotify.com")

    # open folder
    elif "open folder" in query:
        speak("Opening your Chote directory.")
        os.startfile(os.getcwd())

    # weather feature
    elif "weather" in query:
        import re
        city = re.sub(r".*weather in\s*", "", query, flags=re.IGNORECASE).strip()
        if not city:
            speak("Please specify a city name, like 'what's the weather in Mumbai'.")
            return "ok"

        api_key = "Ykzgvy6CIVM3BCzwSshZOAwZF1Wplxwd"  # Tomorrow.io key
        try:
            url = f"https://api.tomorrow.io/v4/weather/realtime?location={city}&apikey={api_key}"
            res = requests.get(url).json()

            if "data" in res and "values" in res["data"]:
                temp = res["data"]["values"]["temperature"]
                humidity = res["data"]["values"].get("humidity")
                speak(f"In {city}, it's currently {temp}°C with {humidity}% humidity.")
            else:
                speak("Sorry, I couldn't get the weather for that city.")
        except Exception:
            speak("Network or API issue detected.")


    # jokes
    elif "joke" in query or "funny" in query:
        joke_text = pyjokes.get_joke()
        speak(joke_text)

    # exit assistant
    elif "exit" in query or "quit" in query:
        speak("Shutting down now. Goodbye!")
        return "exit"

    # fallback
    else:
        speak("I'm still learning that. Please try another request.")

    return "ok"
