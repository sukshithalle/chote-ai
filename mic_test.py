import sounddevice as sd
import numpy as np

device_index = None  # Set manually later if needed
print("Available input devices:")
devices = sd.query_devices()
for i, d in enumerate(devices):
    if d['max_input_channels'] > 0:
        print(f"{i}: {d['name']}")

if device_index is None:
    device_index = int(input("\nEnter the index of your microphone: "))

print("Recording 3 seconds... start speaking.")
recording = sd.rec(int(3 * 16000), samplerate=16000, channels=1, device=device_index)
sd.wait()

volume = np.max(np.abs(recording))
print("Volume detected:", volume)

if volume > 0.05:
    print("✅ Microphone is working — Python can hear you!")
else:
    print("❌ No voice detected — wrong device index or muted mic.")
