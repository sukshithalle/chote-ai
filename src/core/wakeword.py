import sounddevice as sd
import numpy as np
import queue
import speech_recognition as sr
from src.core.voice_engine import speak
from src.core.voice_input import listen
from src.core.nlp_brain import process_command


def activate_assistant():
    recognizer = sr.Recognizer()
    speak("Chote is now listening for your voice. Just say 'Hey' to wake me up.")

    device_index = 2  # use your working microphone index

    # noise calibration
    with sr.Microphone(device_index) as source:
        recognizer.adjust_for_ambient_noise(source, duration=3)
        print("Calibrated for ambient noise...\n")

    audio_q = queue.Queue()
    stop_listening = False

    def callback(indata, frames, time, status):
        if status:
            print("Audio Status:", status)

        # amplify slightly for low voice
        data_np = np.frombuffer(indata, dtype=np.int16).astype(np.float32)
        data_np = data_np * 3.0 / (np.max(np.abs(data_np)) + 1e-5)
        amplified = data_np.astype(np.int16).tobytes()
        audio_q.put(amplified)

        # dynamic mic volume bar
        vol_level = np.linalg.norm(data_np) / len(data_np)
        bar = "•" * int(vol_level * 70)
        print(f"\rListening {bar:<70}", end="")

    print("\nListening for your voice...\n")

    with sd.InputStream(device=device_index, samplerate=16000, channels=1, callback=callback):
        buffer = b""
        chunk_duration = 3
        sample_rate = 16000
        bytes_per_sample = 2
        chunk_size = int(sample_rate * bytes_per_sample * chunk_duration)

        while True:
            if stop_listening:
                break

            try:
                data = audio_q.get()
                buffer += data

                if len(buffer) >= chunk_size:
                    audio_data = sr.AudioData(buffer, sample_rate, bytes_per_sample)
                    buffer = b""
                    try:
                        text = recognizer.recognize_google(audio_data, language="en-US").lower()
                        if text.strip():
                            print(f"\nHeard: {text}")
                    except sr.UnknownValueError:
                        continue

                    # trigger words simplified
                    wake_phrases = ["hey", "hay", "hi", "heyy"]

                    if any(text.startswith(phrase) for phrase in wake_phrases):
                        print("Wake word detected.")
                        speak("Yes, I'm listening.")

                        sd.stop()  # release mic for next input

                        try:
                            query = listen()
                            print("User said:", query)
                            if not query:
                                speak("Sorry, I couldn't hear you clearly.")
                                sd.start()
                                continue

                            result = process_command(query)
                            print("Command result:", result)

                            if result == "exit":
                                speak("Goodbye.")
                                stop_listening = True
                                break
                            elif result:
                                speak(str(result))
                            else:
                                speak("Command processed, but no answer available.")

                        except Exception as e:
                            print("Error while processing command:", e)
                            speak("Something went wrong.")

                        sd.start()  # resume continuous listening

            except sr.RequestError:
                speak("Network or microphone issue detected.")
                break
            except KeyboardInterrupt:
                print("\nStopped manually.")
                break

    speak("Wake-word detection ended.")
    print("Chote stopped listening.")


if __name__ == "__main__":
    activate_assistant()
