"""Tests for IndicSpeak AI ASR module."""

import numpy as np
import pytest

from indic_speak_ai import load_asr_model
from indic_speak_ai.asr.config import get_language_config, get_supported_languages


def test_supported_languages():
    """Test that supported languages are returned."""
    langs = get_supported_languages()
    assert isinstance(langs, list)
    assert len(langs) > 0
    assert "telugu" in langs


def test_language_config():
    """Test getting language configuration."""
    config = get_language_config("telugu")
    assert config["language_code"] == "te"
    assert config["language_name"] == "Telugu"
    assert "model_id" in config


def test_load_telugu_model():
    """Test loading Telugu ASR model."""
    model = load_asr_model("telugu")
    assert model is not None
    assert model.language == "telugu"
    assert model.config["language_code"] == "te"


def test_model_transcribe_dummy():
    """Test transcribing dummy audio."""
    model = load_asr_model("telugu")

    # Create dummy audio (1 second of silence at 16kHz)
    dummy_audio = np.zeros(16000, dtype=np.float32)

    result = model.transcribe(dummy_audio, return_timestamps=False)
    assert result is not None
    assert hasattr(result, 'text')
    assert hasattr(result, 'confidence')
    assert hasattr(result, 'language')
    assert result.language == "te"


def test_invalid_language():
    """Test that invalid language raises error."""
    with pytest.raises(ValueError):
        load_asr_model("invalid_language")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

