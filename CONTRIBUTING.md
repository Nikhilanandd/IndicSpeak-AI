# Contributing to IndicSpeak AI

Thank you for your interest in contributing to IndicSpeak AI! This document provides guidelines and instructions for contributing.

## Code of Conduct

By participating in this project, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md).

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in [Issues](https://github.com/yourusername/IndicSpeak-AI/issues)
2. If not, create a new issue with:
   - Clear title and description
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details (OS, Python version, GPU/CPU)
   - Audio sample (if applicable)

### Suggesting Features

1. Check existing issues for similar requests
2. Create a new issue with:
   - Clear description of the feature
   - Use cases and benefits
   - Possible implementation approach

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes
4. Run tests and linting:
   ```bash
   uv run ruff check .
   uv run mypy src/
   uv run pytest tests/ -v
   ```
5. Commit with clear messages
6. Push to your fork and create a Pull Request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/IndicSpeak-AI.git
cd IndicSpeak-AI

# Install dependencies with uv
uv sync --extra dev

# Install pre-commit hooks
uv run pre-commit install

# Run tests
uv run pytest tests/ -v
```

## Coding Standards

- **Python**: 3.10+
- **Formatter**: Ruff (run `uv run ruff format .`)
- **Linter**: Ruff (run `uv run ruff check .`)
- **Type Checking**: MyPy (run `uv run mypy src/`)
- **Tests**: Pytest with coverage

### Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add Tamil language support
fix: handle empty audio files in transcribe
docs: update README with installation instructions
test: add batch transcription tests
refactor: simplify ASR model loading
```

## Project Structure

```
IndicSpeak-AI/
├── src/indic_speak_ai/
│   ├── __init__.py
│   ├── cli.py
│   └── asr/
│       ├── __init__.py
│       ├── asr.py
│       └── config.py
├── examples/
├── tests/
├── pyproject.toml
├── README.md
├── CHANGELOG.md
├── LICENSE
├── CONTRIBUTING.md
└── CODE_OF_CONDUCT.md
```

## Adding New Languages

1. Add language config to `src/indic_speak_ai/asr/config.py`
2. Verify model is accessible (public or gated with access)
3. Add tests in `tests/test_asr.py`
4. Update README with model details
5. Update CHANGELOG.md

## Testing Guidelines

- Write tests for new functionality
- Maintain >80% code coverage
- Use descriptive test names: `test_transcribe_returns_text_for_valid_audio`
- Mock external dependencies (HF Hub, network calls)

## Documentation

- Update README.md for user-facing changes
- Update docstrings for API changes
- Add examples for new features

## License

By contributing, you agree that your contributions will be licensed under the GPL v3 License.