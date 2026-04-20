import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np
import os


def record_audio():
    fs = 16000
    duration = 7

    print("Speak now...")

    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()

    # Convert float32 to int16
    audio = np.int16(audio * 32767)

    # Ensure input folder exists
    os.makedirs("../input", exist_ok=True)

    write("../input/input.wav", fs, audio)

    print("Audio recorded successfully")


if __name__ == "__main__":
    record_audio()