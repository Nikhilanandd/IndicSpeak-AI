"""
Example usage of IndicSpeak AI with Swecha Gonthuka ASR (Telugu).
"""

from indic_speak_ai import load_asr_model
from indic_speak_ai.asr.config import get_supported_languages

# Load Telugu ASR model (Swecha Gonthuka - publicly available)
print("Loading Telugu ASR model (Swecha Gonthuka)...")
model = load_asr_model("telugu")

print("Model loaded successfully!")
print(f"Model ID: {model.model_id}")
print(f"Language: {model.language}")
print(f"Sample Rate: {model.config['sample_rate']}")

# Test with a sample audio file (replace with actual audio path)
# result = model.transcribe("path/to/audio.wav")
# print(f"Transcription: {result.text}")

# List all supported languages
print(f"\nSupported languages: {get_supported_languages()}")

# Note: Some models (Hindi, Tamil, etc.) are gated on Hugging Face and require authentication
# To use them, you need to:
# 1. Request access at https://huggingface.co/ai4bharat/indicwav2vec-hindi
# 2. Set HF_TOKEN environment variable or login with `huggingface-cli login`
