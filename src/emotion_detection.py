from transformers import pipeline
from translate_text import translate
import re
import numpy as np

# Load emotion classifier
emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    return_all_scores=True
)


def split_sentences(text):
    # Handle common contrast words
    text = re.sub(r"\b(but|however|although|though)\b", ".", text, flags=re.IGNORECASE)

    sentences = re.split(r'[.!?]+', text)
    return [s.strip() for s in sentences if s.strip()]


def detect_emotion(text, source_lang):
    if not text or not text.strip():
        return "neutral", 0.0, "neutral", 0.0

    # Translate to English if needed
    try:
        if source_lang != "en":
            text = translate(text, source_lang, "en")
    except Exception:
        return "neutral", 0.0, "neutral", 0.0

    sentences = split_sentences(text)

    if not sentences:
        return "neutral", 0.0, "neutral", 0.0

    emotion_scores = []

    for sentence in sentences:
        try:
            results = emotion_classifier(sentence)[0]
        except Exception:
            continue

        score_dict = {res["label"].lower(): res["score"] for res in results}
        emotion_scores.append(score_dict)

    if not emotion_scores:
        return "neutral", 0.0, "neutral", 0.0

    # Average emotion scores across sentences
    avg_scores = {}

    for key in emotion_scores[0]:
        avg_scores[key] = np.mean([score[key] for score in emotion_scores])

    # Sort emotions by score
    sorted_emotions = sorted(
        avg_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    top_emotion, top_score = sorted_emotions[0]
    second_emotion, second_score = sorted_emotions[1]

    CONFIDENCE_THRESHOLD = 0.05

    # If emotions are extremely close, mark as neutral
    if abs(top_score - second_score) < CONFIDENCE_THRESHOLD and top_score < 0.6:
        return "neutral", round(top_score * 100, 2), second_emotion, round(second_score * 100, 2)

    EMOTION_MAP = {
        "joy": "joy",
        "sadness": "sadness",
        "anger": "anger",
        "fear": "fear",
        "surprise": "surprise",
        "neutral": "neutral"
    }

    final_emotion = EMOTION_MAP.get(top_emotion, "neutral")

    confidence = round(top_score * 100, 2)
    second_confidence = round(second_score * 100, 2)

    return final_emotion, confidence, second_emotion, second_confidence