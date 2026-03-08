from langdetect import detect
from deep_translator import GoogleTranslator
import re


def detect_language(text):

    text = text.strip()

    # if only English characters → treat as English
    if re.fullmatch(r"[A-Za-z0-9 ?!.,']+", text):
        return "en"

    try:
        return detect(text)
    except:
        return "en"


def translate_to_english(text):
    return GoogleTranslator(source="auto", target="en").translate(text)


def translate_to_user(text, lang):

    if lang == "en":
        return text

    try:
        return GoogleTranslator(source="en", target=lang).translate(text)
    except:
        return text