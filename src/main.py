from record_audio import record_audio
from speech_to_text import speech_to_text
from translate_text import translate
from text_to_speech import speak
from emotion_detection import detect_emotion
from gesture_mapping import get_gesture
from gesture_display import show_gesture
import sys

# ------------------ INTENSITY FUNCTION ------------------
def get_intensity(confidence):
    return "High" if confidence >= 60 else "Low"

# ------------------ LANGUAGES ------------------
LANGUAGES = {
    "0": ("English", "en"),
    "1": ("Hindi", "hi"),
    "2": ("Tamil", "ta"),
    "3": ("Telugu", "te"),
    "4": ("French", "fr"),
    "5": ("Spanish", "es"),
    "6": ("German", "de"),
    "7": ("Italian", "it"),
    "8": ("Russian", "ru"),
    "9": ("Japanese", "ja"),
    "10": ("Korean", "ko")
}

print("\nAvailable Output Languages:")
for key, value in LANGUAGES.items():
    print(f"{key}. {value[0]}")

choice = input("\nEnter language number: ").strip()

if choice not in LANGUAGES:
    print("Invalid selection")
    sys.exit()

language_name, target_lang = LANGUAGES[choice]
print(f"\nSelected Output Language: {language_name}")

# ------------------ RECORD AUDIO ------------------
record_audio()

# ------------------ SPEECH TO TEXT ------------------
text, source_lang = speech_to_text()

if not text.strip():
    print("No speech detected.")
    sys.exit()

print("Recognized Text:", text)
print("Detected Input Language:", source_lang)

# ------------------ EMOTION DETECTION ------------------
emotion, confidence, second_emotion, second_confidence = detect_emotion(text, source_lang)

#  Intensity (UPDATED)
intensity = get_intensity(confidence)

print(f"Detected Emotion: {emotion} ({intensity})")
print(f"Confidence: {confidence:.2f}%")
print("Second Emotion:", second_emotion)
print(f"Second Emotion Confidence: {second_confidence:.2f}%")

# ------------------ GESTURE ------------------
gesture_text, gesture_image = get_gesture(emotion, intensity)
print("Mapped Gesture:", gesture_text)

# Display gesture
show_gesture(f"../gesture_images/{gesture_image}", emotion, gesture_text)

# ------------------ TRANSLATION ------------------
if source_lang == target_lang:
    translated_text = text
else:
    sentences = [
        s.strip()
        for s in text.replace("?", ".").replace("!", ".").split(".")
        if s.strip()
    ]

    translated_sentences = []

    for s in sentences:
        translated = translate(s, source_lang, target_lang)
        translated_sentences.append(translated)

    translated_text = " ".join(translated_sentences)

print("Final Text:", translated_text)

# ------------------ SPEECH ------------------
speak(translated_text, target_lang, emotion, intensity)

print("\nEchoLink finished successfully.")