from app.utils.text_cleaner import clean_text

def analyze_text(text: str) -> dict:
    cleaned = clean_text(text)
    return {
        "original": text,
        "cleaned": cleaned,
        "length": len(cleaned.split())
    }
