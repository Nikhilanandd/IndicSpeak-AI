# IndicSpeak AI

Indic Language Speech Recognition using wav2vec2 models from Hugging Face Hub.

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-GPL%20v3-red.svg)](LICENSE)
[![Tests](https://github.com/nikhil/IndicSpeak-AI/workflows/tests/badge.svg)](https://github.com/nikhil/IndicSpeak-AI/actions)
[![Code Style](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Type Checking](https://img.shields.io/badge/type%20checking-mypy-blue.svg)](https://github.com/mypyc/mypy)

## Overview

IndicSpeak AI provides Automatic Speech Recognition (ASR) for Indian regional languages using state-of-the-art wav2vec2 models from Hugging Face Hub. The project is designed for building AI-powered assistive learning systems for languages like Telugu, Hindi, Tamil, and more.

## Supported Languages

| Language | Model | Status | Source |
|----------|-------|--------|--------|
| **Telugu** | `swechatelangana/swecha-gonthuka-asr` | ✅ Public | [Swecha Gonthuka](https://huggingface.co/swechatelangana/swecha-gonthuka-asr) |
| Hindi | `ai4bharat/indicwav2vec-hindi` | 🔒 Gated | AI4Bharat |
| Tamil | `ai4bharat/indicwav2vec-tamil` | 🔒 Gated | AI4Bharat |
| Marathi | `ai4bharat/indicwav2vec-marathi` | 🔒 Gated | AI4Bharat |
| Gujarati | `ai4bharat/indicwav2vec-gujarati` | 🔒 Gated | AI4Bharat |
| Bengali | `ai4bharat/indicwav2vec-bengali` | 🔒 Gated | AI4Bharat |
| Kannada | `ai4bharat/indicwav2vec-kannada` | 🔒 Gated | AI4Bharat |
| Malayalam | `ai4bharat/indicwav2vec-malayalam` | 🔒 Gated | AI4Bharat |
| Odia | `ai4bharat/indicwav2vec-odia` | 🔒 Gated | AI4Bharat |
| Punjabi | `ai4bharat/indicwav2vec-punjabi` | 🔒 Gated | AI4Bharat |

> **Note**: Models marked 🔒 Gated require authentication on Hugging Face Hub. You must request access at the model page and set `HF_TOKEN` environment variable or run `huggingface-cli login`.

### Swecha Gonthuka ASR (Telugu)

Telugu automatic speech recognition model (wav2vec2-based), trained on the **Swecha Gonthuka dataset**.

- **Training data**: Swecha Gonthuka dataset
- **Language**: Telugu (te)
- **Architecture**: wav2vec2-base
- **Sample rate**: 16kHz
- **Framework**: PyTorch / Transformers
- **Format**: Safetensors
- **Evaluation**: Telugu-only test sets with Character Error Rate (CER)

## Installation

```bash
# Using uv (recommended)
uv sync

# Using pip
pip install -e .

# With development dependencies
uv sync --extra dev
```

## Quick Start

### Python API

```python
from indic_speak_ai import load_asr_model

# Load Telugu ASR model (publicly available)
model = load_asr_model("telugu")

# Transcribe audio file
result = model.transcribe("audio.wav")
print(f"Transcription: {result.text}")
print(f"Language: {result.language}")
print(f"Confidence: {result.confidence:.2f}")

# Batch transcription
results = model.transcribe_batch(["audio1.wav", "audio2.wav"])
```

### CLI

```bash
# Transcribe single file
uv run indic-speak-ai transcribe audio.wav --language telugu

# Batch transcribe
uv run indic-speak-ai batch audio1.wav audio2.wav --language telugu

# List supported languages
uv run indic-speak-ai languages
```

## Project Structure

```
IndicSpeak-AI/
├── src/indic_speak_ai/
│   ├── __init__.py          # Main exports
│   ├── cli.py               # CLI entry point
│   └── asr/
│       ├── __init__.py      # ASR module exports
│       ├── asr.py           # Main ASR model wrapper
│       └── config.py        # Language configurations
├── examples/
│   └── basic_usage.py       # Usage examples
├── tests/
│   └── test_asr.py          # Unit tests
├── pyproject.toml           # Project configuration
├── README.md                # This file
├── CHANGELOG.md             # Version history
├── LICENSE                  # GPL v3 license
├── CONTRIBUTING.md          # Contribution guidelines
└── CODE_OF_CONDUCT.md       # Community standards
```

## Development

```bash
# Install dev dependencies
uv sync --extra dev

# Run tests
uv run pytest tests/ -v

# Lint code
uv run ruff check .
uv run ruff format .

# Type check
uv run mypy src/

# Run pre-commit hooks
uv run pre-commit run --all-files
```

## Configuration

The ASR model supports the following options:

```python
model = load_asr_model(
    language="telugu",           # Language code
    model_id="custom/model-id",  # Override model (optional)
    use_pipeline=True,           # Use HF pipeline (default)
    device="cuda"                # Device: cuda, cpu, mps
)
```

## Requirements

- Python >= 3.10
- PyTorch >= 2.2
- Transformers >= 4.38
- Librosa >= 0.10
- Accelerate >= 0.27

## Citation

If you use Swecha Gonthuka ASR in your research, please cite:

```bibtex
@misc{swecha-gonthuka-asr,
  title={Swecha Gonthuka ASR: Telugu Automatic Speech Recognition},
  author={Swecha Telangana},
  year={2024},
  publisher={Hugging Face},
  howpublished={\url{https://huggingface.co/swechatelangana/swecha-gonthuka-asr}}
}
```

## License

This project is licensed under the **GNU General Public License v3.0** - see the [LICENSE](LICENSE) file for details.

Model licenses vary by model - check individual model cards on Hugging Face Hub.

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on:
- Reporting issues
- Submitting pull requests
- Adding new languages
- Code style and testing

## Community

- [Issues](https://github.com/nikhil/IndicSpeak-AI/issues) - Bug reports and feature requests
- [Discussions](https://github.com/nikhil/IndicSpeak-AI/discussions) - Questions and ideas
- [Code of Conduct](CODE_OF_CONDUCT.md) - Community standards