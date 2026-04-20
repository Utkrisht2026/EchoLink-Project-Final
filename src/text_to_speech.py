from gtts import gTTS
from pydub import AudioSegment
import os
import random
import re


# ------------------ SPEED ------------------
def change_speed(sound, speed=1.0):
    return sound._spawn(sound.raw_data, overrides={
        "frame_rate": int(sound.frame_rate * speed)
    }).set_frame_rate(sound.frame_rate)


# ------------------ PITCH ------------------
def change_pitch(sound, semitones):
    new_sample_rate = int(sound.frame_rate * (2.0 ** (semitones / 12.0)))
    pitched = sound._spawn(sound.raw_data, overrides={
        "frame_rate": new_sample_rate
    })
    return pitched.set_frame_rate(sound.frame_rate)


# ------------------ PITCH VARIATION ------------------
def add_pitch_variation(sound):
    parts = []
    duration = len(sound)
    segment_length = duration // 3

    for i in range(3):
        segment = sound[i * segment_length:(i + 1) * segment_length]

        if i == 0:
            segment = change_pitch(segment, -0.3)
        elif i == 1:
            segment = change_pitch(segment, 0.3)
        else:
            segment = change_pitch(segment, 0)

        parts.append(segment)

    return sum(parts)


# ------------------ MAIN SPEAK FUNCTION ------------------
def speak(text, lang, emotion="neutral", intensity="Low"):

    if not text.strip():
        return

    os.makedirs("../output", exist_ok=True)

    #  BETTER SENTENCE SPLITTING
    sentences = re.split(r'(?<=[.!?]) +', text)

    # ------------------ EMOTION + INTENSITY ------------------
    if emotion == "joy":
        if intensity == "High":
            speed, pause, pitch, gain = 1.15, 350, 2, 3
        else:
            speed, pause, pitch, gain = 1.05, 500, 1, 2

    elif emotion == "sadness":
        if intensity == "High":
            speed, pause, pitch, gain = 0.85, 1200, -2, -3
        else:
            speed, pause, pitch, gain = 0.9, 900, -1, -2

    elif emotion == "anger":
        if intensity == "High":
            speed, pause, pitch, gain = 1.1, 600, 2, 4
        else:
            speed, pause, pitch, gain = 1.05, 700, 1, 2

    elif emotion == "fear":
        if intensity == "High":
            speed, pause, pitch, gain = 0.9, 1100, 2, -1
        else:
            speed, pause, pitch, gain = 0.95, 900, 1, -1

    elif emotion == "surprise":
        if intensity == "High":
            speed, pause, pitch, gain = 1.15, 400, 3, 2
        else:
            speed, pause, pitch, gain = 1.05, 600, 2, 1

    else:
        speed, pause, pitch, gain = 1.0, 800, 0, 0

    combined_audio = AudioSegment.empty()
    temp_files = []

    for i, sentence in enumerate(sentences):

        sentence = sentence.strip()
        if not sentence:
            continue

        temp_file = f"../output/temp_{i}.mp3"
        temp_files.append(temp_file)

        #  Generate TTS
        tts = gTTS(text=sentence, lang=lang)
        tts.save(temp_file)

        sound = AudioSegment.from_file(temp_file)

        #  SMOOTH HUMAN VARIATION
        speed_variation = speed + random.uniform(-0.02, 0.02)
        sound = change_speed(sound, speed_variation)

        sound = change_pitch(sound, pitch)
        sound = add_pitch_variation(sound)

        sound = sound + gain

        combined_audio += sound

        #  NATURAL PAUSE
        human_pause = pause + random.randint(100, 300)
        combined_audio += AudioSegment.silent(duration=human_pause)

    final_output = "../output/final_output.mp3"
    combined_audio.export(final_output, format="mp3")

    # Cleanup
    for f in temp_files:
        if os.path.exists(f):
            os.remove(f)

    os.system(f"start {final_output}")