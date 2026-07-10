"""IndicSpeak AI - Indic Language Speech Recognition."""

from .asr import ASRModel, ASRResult, load_asr_model
from .asr.config import get_supported_languages

__version__ = "0.1.0"
__all__ = ["ASRModel", "load_asr_model", "ASRResult", "get_supported_languages"]

