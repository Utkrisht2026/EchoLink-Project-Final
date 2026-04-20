import tkinter as tk
from tkinter import ttk
import threading
import os
from PIL import Image, ImageTk, ImageSequence

from record_audio import record_audio
from speech_to_text import speech_to_text
from translate_text import translate
from emotion_detection import detect_emotion
from gesture_mapping import get_gesture
from gesture_display import show_gesture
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
    "joy": "#FFD700", "sadness": "#1E90FF", "anger": "#FF4C4C",
    "fear": "#9370DB", "surprise": "#FFA500", "neutral": "#333333"
}

def get_intensity(confidence):
    return "High" if confidence >= 60 else "Low"

#  GLOBAL ANIMATION CONTROL
current_animation = None

# ------------------ UI ------------------
root = tk.Tk()
root.title("EchoLink Speech Translator")
root.geometry("850x900")
root.configure(bg="#F2F6FC")

tk.Label(root, text="EchoLink Speech Translator",
         font=("Segoe UI", 22, "bold"),
         bg="#F2F6FC", fg="#1F3C88").pack(pady=10)

tk.Label(root,
         text="Built by Utkrisht Jalan and Ishaan Singh | Expressive Translator",
         font=("Segoe UI", 10),
         bg="#F2F6FC", fg="#555").pack()

lang_combo = ttk.Combobox(root, values=list(LANGUAGES.keys()))
lang_combo.current(0)
lang_combo.pack(pady=10)

status_label = tk.Label(root, text="Status: Ready", fg="green", bg="#F2F6FC")
status_label.pack()

output_box = tk.Text(root, height=10, width=95)
output_box.pack(pady=10)

emotion_label = tk.Label(root,
                         text="Emotion: -",
                         font=("Segoe UI Emoji", 18, "bold"),
                         bg="#F2F6FC")
emotion_label.pack(pady=5)

confidence_label = tk.Label(root, text="Confidence: -", bg="#F2F6FC")
confidence_label.pack()

second_emotion_label = tk.Label(root, text="Second Emotion: -", bg="#F2F6FC")
second_emotion_label.pack()

second_conf_label = tk.Label(root, text="Second Emotion Confidence: -", bg="#F2F6FC")
second_conf_label.pack()

gesture_label = tk.Label(root, text="Gesture: -", bg="#F2F6FC")
gesture_label.pack()

image_label = tk.Label(root, bg="#F2F6FC")
image_label.pack(pady=10)

# ------------------ PIPELINE ------------------
def run_pipeline():
    global current_animation

    try:
        btn.config(state=tk.DISABLED)

        # 🔥 STOP OLD ANIMATION
        if current_animation:
            root.after_cancel(current_animation)
            current_animation = None

        # Reset UI
        output_box.delete("1.0", tk.END)
        emotion_label.config(text="Emotion: -")
        confidence_label.config(text="Confidence: -")
        second_emotion_label.config(text="Second Emotion: -")
        second_conf_label.config(text="Second Emotion Confidence: -")
        gesture_label.config(text="Gesture: -")
        image_label.config(image="")

        status_label.config(text="Status: Recording...", fg="orange")
        root.update()

        record_audio()

        status_label.config(text="Status: Processing...", fg="blue")
        root.update()

        text, source_lang = speech_to_text()

        if not text.strip():
            status_label.config(text="Status: No speech detected", fg="red")
            return

        output_box.insert(tk.END, f"Recognized Text:\n{text}\n\n")

        # Emotion
        emotion, confidence, second_emotion, second_confidence = detect_emotion(text, source_lang)
        intensity = get_intensity(confidence)

        emoji = EMOJI_MAP.get(emotion, "🙂")
        color = COLOR_MAP.get(emotion, "#333")

        emotion_label.config(
            text=f"  {emoji}  {emotion.capitalize()} ({intensity})",
            fg=color
        )

        confidence_label.config(text=f"Confidence: {confidence:.2f}%")
        second_emotion_label.config(text=f"Second Emotion: {second_emotion}")
        second_conf_label.config(text=f"Second Emotion Confidence: {second_confidence:.2f}%")

        # Gesture
        gesture_text, gesture_image = get_gesture(emotion, intensity)
        gesture_label.config(text=f"Gesture: {gesture_text}")

        # Translation
        target_lang = LANGUAGES[lang_combo.get()]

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

        output_box.insert(tk.END, f"\nTranslated Text:\n{translated_text}\n")

        # Speech
        speak(translated_text, target_lang, emotion, intensity)

        # GIF
        image_path = f"../gesture_images/{gesture_image}"
        show_gesture(image_path, emotion, gesture_text)

        if os.path.exists(image_path):
            gif = Image.open(image_path)
            frames = [ImageTk.PhotoImage(frame.copy()) for frame in ImageSequence.Iterator(gif)]

            def update(i):
                global current_animation
                image_label.config(image=frames[i])
                root.update()
                current_animation = root.after(100, update, (i + 1) % len(frames))

            update(0)

        status_label.config(text="Status: Completed", fg="green")

    finally:
        btn.config(state=tk.NORMAL)

# Button
btn = tk.Button(root, text="🎙 Record & Translate",
                command=lambda: threading.Thread(target=run_pipeline, daemon=True).start())
btn.pack(pady=20)

root.mainloop()