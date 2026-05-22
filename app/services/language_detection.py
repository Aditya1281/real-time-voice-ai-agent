from langdetect import detect

def detect_language(text: str):

    text = text.lower()

    hindi_words = ["mujhe", "kal", "karna", "hai", "appointment"]
    tamil_words = ["வேண்டும்", "நாளைக்கு"]

    if any(word in text for word in hindi_words):
        return "hi"

    if any(word in text for word in tamil_words):
        return "ta"

    try:
        language = detect(text)
        return language

    except Exception:
        return "unknown"