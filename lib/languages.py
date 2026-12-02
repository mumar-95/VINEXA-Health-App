"""Supported languages for VINEXA Health ATM Phase 1."""

from __future__ import annotations

from typing import TypedDict


class LanguageOption(TypedDict):
    code: str
    label: str
    native_name: str
    display: str
    flag: str


LANGUAGES: list[LanguageOption] = [
    {
        "code": "en",
        "label": "English",
        "native_name": "English",
        "display": "English",
        "flag": "🇺🇸",
    },
    {
        "code": "te",
        "label": "Telugu",
        "native_name": "తెలుగు",
        "display": "తెలుగు (Telugu)",
        "flag": "🇮🇳",
    },
    {
        "code": "hi",
        "label": "Hindi",
        "native_name": "हिन्दी",
        "display": "हिन्दी (Hindi)",
        "flag": "🇮🇳",
    },
    {
        "code": "ta",
        "label": "Tamil",
        "native_name": "தமிழ்",
        "display": "தமிழ் (Tamil)",
        "flag": "🇮🇳",
    },
    {
        "code": "kn",
        "label": "Kannada",
        "native_name": "ಕನ್ನಡ",
        "display": "ಕನ್ನಡ (Kannada)",
        "flag": "🇮🇳",
    },
]

LANGUAGE_BY_CODE = {lang["code"]: lang for lang in LANGUAGES}
DEFAULT_LANGUAGE_CODE = "en"


def get_language_by_code(code: str) -> LanguageOption:
    return LANGUAGE_BY_CODE.get(code, LANGUAGES[0])
