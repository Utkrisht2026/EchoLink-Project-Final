import streamlit as st
import os
import base64

from record_audio import record_audio
from speech_to_text import speech_to_text
from translate_text import translate
from emotion_detection import detect_emotion
from gesture_mapping import get_gesture
from text_to_speech import speak

# ------------------ CONFIG ------------------
LANGUAGES = {
    "English": "en", "Hindi": "hi", "Tamil": "ta", "Telugu": "te",
    "French": "fr", "Spanish": "es", "German": "de", "Italian": "it",
    "Russian": "ru", "Japanese": "ja", "Korean": "ko"
}

EMOJI_MAP = {
    "joy": "😄", "sadness": "😢", "anger": "😠",
    "fear": "😨", "surprise": "😲", "neutral": "🙂"
}

COLOR_MAP = {
    "joy": "#FFD700",
    "sadness": "#1E90FF",
    "anger": "#FF4C4C",
    "fear": "#9370DB",
    "surprise": "#FFA500",
    "neutral": "#333333"
}

def get_intensity(confidence):
    return "High" if confidence >= 60 else "Low"

# ------------------ UI ------------------
st.set_page_config(page_title="EchoLink", layout="centered")

st.title("🎙 EchoLink Speech Translator")
st.caption("Built by Utkrisht Jalan and Ishaan Singh | Expressive Translator")

target_language_name = st.selectbox(
    "Select Output Language",
    list(LANGUAGES.keys())
)

# ------------------ PIPELINE ------------------
if st.button("Record & Translate"):

    try:
        # Recording
        with st.spinner("Recording audio..."):
            record_audio()

        # Speech to text
        with st.spinner("Converting speech to text..."):
            text, source_lang = speech_to_text()

        if not text.strip():
            st.error("No speech detected.")
            st.stop()

        st.subheader("Recognized Text")
        st.write(text)
        st.write(f"Detected Input Language: `{source_lang}`")

        # Emotion detection
        with st.spinner("Detecting emotion..."):
            emotion, confidence, second_emotion, second_confidence = detect_emotion(text, source_lang)

        intensity = get_intensity(confidence)
        emoji = EMOJI_MAP.get(emotion, "🙂")
        color = COLOR_MAP.get(emotion, "#333333")

        # Emotion Display
        st.subheader("Detected Emotion")
        st.markdown(
            f"<h3 style='color:{color}'>{emoji} {emotion.upper()} ({intensity})</h3>",
            unsafe_allow_html=True
        )

        st.write(f"Confidence: {confidence:.2f}%")
        st.write(f"Second Emotion: **{second_emotion.upper()}**")
        st.write(f"Second Emotion Confidence: {second_confidence:.2f}%")

        # Gesture
        gesture_text, gesture_image = get_gesture(emotion, intensity)
        st.write(f"Gesture: {gesture_text}")

        image_path = f"../gesture_images/{gesture_image}"

        #  FINAL GIF (ALWAYS ANIMATES)
        if os.path.exists(image_path):
            with open(image_path, "rb") as f:
                data = f.read()
                encoded = base64.b64encode(data).decode()

                st.markdown(
                    f'<img src="data:image/gif;base64,{encoded}" width="300">',
                    unsafe_allow_html=True
                )

        # Translation
        with st.spinner("Translating text..."):
            target_lang = LANGUAGES[target_language_name]

            if source_lang == target_lang:
                translated_text = text
            else:
                sentences = [
                    s.strip()
                    for s in text.replace("?", ".").replace("!", ".").split(".")
                    if s.strip()
                ]
                translated_text = " ".join([
                    translate(s, source_lang, target_lang)
                    for s in sentences
                ])

        st.subheader("Translated Text")
        st.write(translated_text)

        # Speech
        with st.spinner("Generating speech output..."):
            speak(translated_text, target_lang, emotion, intensity)

        st.success("Completed Successfully!")

    except Exception as e:
        st.error("Something went wrong.")
        st.text(str(e))