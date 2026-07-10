"""Language configurations for Indic ASR models."""

from typing import TypedDict


class LanguageConfig(TypedDict):
    """Language configuration type."""

    language_code: str
    language_name: str
    model_id: str
    sample_rate: int


LANGUAGE_CONFIGS: dict[str, LanguageConfig] = {
    "telugu": {
        "language_code": "te",
        "language_name": "Telugu",
        "model_id": "swechatelangana/swecha-gonthuka-asr",
        "sample_rate": 16000,
    },
    "hindi": {
        "language_code": "hi",
        "language_name": "Hindi",
        "model_id": "ai4bharat/indicwav2vec-hindi",
        "sample_rate": 16000,
    },
    "tamil": {
        "language_code": "ta",
        "language_name": "Tamil",
        "model_id": "ai4bharat/indicwav2vec-tamil",
        "sample_rate": 16000,
    },
    "marathi": {
        "language_code": "mr",
        "language_name": "Marathi",
        "model_id": "ai4bharat/indicwav2vec-marathi",
        "sample_rate": 16000,
    },
    "gujarati": {
        "language_code": "gu",
        "language_name": "Gujarati",
        "model_id": "ai4bharat/indicwav2vec-gujarati",
        "sample_rate": 16000,
    },
    "bengali": {
        "language_code": "bn",
        "language_name": "Bengali",
        "model_id": "ai4bharat/indicwav2vec-bengali",
        "sample_rate": 16000,
    },
    "kannada": {
        "language_code": "kn",
        "language_name": "Kannada",
        "model_id": "ai4bharat/indicwav2vec-kannada",
        "sample_rate": 16000,
    },
    "malayalam": {
        "language_code": "ml",
        "language_name": "Malayalam",
        "model_id": "ai4bharat/indicwav2vec-malayalam",
        "sample_rate": 16000,
    },
    "odia": {
        "language_code": "or",
        "language_name": "Odia",
        "model_id": "ai4bharat/indicwav2vec-odia",
        "sample_rate": 16000,
    },
    "punjabi": {
        "language_code": "pa",
        "language_name": "Punjabi",
        "model_id": "ai4bharat/indicwav2vec-punjabi",
        "sample_rate": 16000,
    },
}

SUPPORTED_LANGUAGES = list(LANGUAGE_CONFIGS.keys())


def get_supported_languages() -> list[str]:
    """Get list of supported languages."""
    return SUPPORTED_LANGUAGES


def get_language_config(language: str) -> LanguageConfig:
    """Get language configuration."""
    lang = language.lower()
    if lang not in LANGUAGE_CONFIGS:
        raise ValueError(f"Unsupported language: {language}. Supported: {SUPPORTED_LANGUAGES}")
    return LANGUAGE_CONFIGS[lang]


def get_model_id(language: str) -> str:
    """Get model ID for language."""
    return get_language_config(language)["model_id"]

