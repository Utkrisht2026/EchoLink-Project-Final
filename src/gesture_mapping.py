def get_gesture(emotion, intensity):
    emotion = emotion.lower().strip()


    mapping = {
        "joy": {
            "High": ("Feeling very excited and dancing", "joy_high.gif"),
            "Low": ("Feeling happy", "joy_low.gif")
        },
        "sadness": {
            "High": ("Feeling depressed and crying", "sadness_high.gif"),
            "Low": ("Feeling sad", "sadness_low.gif")
        },
        "anger": {
            "High": ("Feeling extremely angry and enraged", "anger_high.gif"),
            "Low": ("Feeling angry and irritated", "anger_low.gif")
        },
        "fear": {
            "High": ("Feeling overwhelmingly scared and terrified", "fear_high.gif"),
            "Low": ("Feeling scared", "fear_low.gif")
        },
        "surprise": {
            "High": ("Feeling astonished and very amazed", "surprise_high.gif"),
            "Low": ("Feeling shocked", "surprise_low.gif")
        },
        "neutral": {
            "High": ("Feeling calm, confident, and relaxed", "neutral_high.gif"),
            "Low": ("Feeling normal", "neutral_low.gif")
        }
    }
    return mapping.get(emotion, mapping["neutral"]).get(intensity, ("Feeling calm, confident, and relaxed", "neutral_high.gif"))