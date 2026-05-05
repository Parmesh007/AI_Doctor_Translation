"""10 Indian languages supported by the Patient Understanding Engine."""

LANGUAGES = [
    {"code": "en", "name": "English",   "native": "English",     "speech": "en-IN", "script": "latin"},
    {"code": "hi", "name": "Hindi",     "native": "हिन्दी",       "speech": "hi-IN", "script": "devanagari"},
    {"code": "ta", "name": "Tamil",     "native": "தமிழ்",        "speech": "ta-IN", "script": "tamil"},
    {"code": "te", "name": "Telugu",    "native": "తెలుగు",       "speech": "te-IN", "script": "telugu"},
    {"code": "bn", "name": "Bengali",   "native": "বাংলা",         "speech": "bn-IN", "script": "bengali"},
    {"code": "mr", "name": "Marathi",   "native": "मराठी",         "speech": "mr-IN", "script": "devanagari"},
    {"code": "kn", "name": "Kannada",   "native": "ಕನ್ನಡ",          "speech": "kn-IN", "script": "kannada"},
    {"code": "gu", "name": "Gujarati",  "native": "ગુજરાતી",      "speech": "gu-IN", "script": "gujarati"},
    {"code": "ml", "name": "Malayalam", "native": "മലയാളം",       "speech": "ml-IN", "script": "malayalam"},
    {"code": "pa", "name": "Punjabi",   "native": "ਪੰਜਾਬੀ",        "speech": "pa-IN", "script": "gurmukhi"},
]
LANG_BY_CODE = {lang["code"]: lang for lang in LANGUAGES}
VALID_CODES = {lang["code"] for lang in LANGUAGES}


def get_lang(code: str) -> dict:
    return LANG_BY_CODE.get(code, LANG_BY_CODE["en"])
