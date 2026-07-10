# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial project structure with ASR module for Indic languages
- Support for Telugu (Swecha Gonthuka ASR - publicly available)
- Configuration for 10 Indian languages: Telugu, Hindi, Tamil, Marathi, Gujarati, Bengali, Kannada, Malayalam, Odia, Punjabi
- CLI with `transcribe`, `batch`, and `languages` commands
- Python API with `load_asr_model()` factory function
- Unit tests with pytest
- Code quality tools: ruff, mypy, pre-commit
- GitHub Actions CI workflow
- Contributing guidelines and Code of Conduct
- GPL v3 license

### Changed
- Moved from nested `indic-speak-ai/` folder to root directory

### Fixed
- Type annotations for mypy compliance
- Pipeline timestamp handling for CTC models

## [0.1.0] - 2025-07-11

### Added
- Initial release
- Telugu ASR using `swechatelangana/swecha-gonthuka-asr` (wav2vec2-based)
- Multi-language configuration framework
- CLI and Python API
- Comprehensive test suite
- Documentation and examples

---

## Upcoming Releases

### [0.2.0] - Planned
- Pronunciation assessment module
- Grammar correction integration
- Real-time streaming ASR
- Web UI with Streamlit
- Hindi model access (requires HF authentication)

### [0.3.0] - Planned
- Tamil, Marathi, Gujarati model integration
- Word-level alignment and confidence scores
- Batch processing optimizations
- Docker support

### [1.0.0] - Planned
- Stable API
- All 10 languages with public models
- Comprehensive documentation
- Performance benchmarks
- Community-contributed models