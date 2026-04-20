import whisper
import os

model = whisper.load_model("medium")

def speech_to_text():
    audio_path = "../input/input.wav"

    if not os.path.exists(audio_path):
        return "", "en"

    result = model.transcribe(
        audio_path,
        temperature=0,                 # keep stable decoding
        beam_size=1,                   # reduce beam search
        best_of=1,                     # reduce multiple attempts
        condition_on_previous_text=False
    )

    text = result["text"].strip()
    language = result["language"]

    return text, language


if __name__ == "__main__":
    text, lang = speech_to_text()
    print(text, lang)