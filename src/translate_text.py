from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

MODEL_NAME = "facebook/nllb-200-distilled-600M"

LANG_MAP = {
    "en": "eng_Latn",
    "hi": "hin_Deva",
    "ta": "tam_Taml",
    "te": "tel_Telu",
    "ur": "urd_Arab",
    "bn": "ben_Beng",
    "mr": "mar_Deva",
    "fr": "fra_Latn",
    "es": "spa_Latn",
    "de": "deu_Latn",
    "it": "ita_Latn",
    "ru": "rus_Cyrl",
    "ja": "jpn_Jpan",
    "ko": "kor_Hang"
}

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

# model in evaluation mode (important for inference speed)
model.eval()


def translate(text, source_lang, target_lang):

    if not text or not text.strip():
        return text

    if source_lang == target_lang:
        return text

    if source_lang not in LANG_MAP or target_lang not in LANG_MAP:
        return "[Translation not supported]"

    src = LANG_MAP[source_lang]
    tgt = LANG_MAP[target_lang]

    tokenizer.src_lang = src

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=200
    )

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            forced_bos_token_id=tokenizer.convert_tokens_to_ids(tgt),
            max_length=200,
            num_beams=3,              # Balanced speed + quality
            early_stopping=True
        )

    return tokenizer.decode(outputs[0], skip_special_tokens=True)