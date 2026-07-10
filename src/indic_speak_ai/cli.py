"""CLI entry point for IndicSpeak AI."""

import argparse
from collections.abc import Sequence
from pathlib import Path

from indic_speak_ai import load_asr_model


def transcribe_command(args: argparse.Namespace) -> None:
    """Handle transcribe command."""
    model = load_asr_model(language=args.language, use_pipeline=not args.no_pipeline)
    result = model.transcribe(args.audio, return_timestamps=args.timestamps)
    print(f"Language: {result.language}")
    print(f"Model: {result.model_name}")
    print(f"Confidence: {result.confidence:.2f}")
    print(f"Transcription: {result.text}")


def batch_transcribe_command(args: argparse.Namespace) -> None:
    """Handle batch transcribe command."""
    model = load_asr_model(language=args.language, use_pipeline=not args.no_pipeline)
    audio_files: Sequence[str | Path] = [Path(f) for f in args.audio_files]
    results = model.transcribe_batch(audio_files)

    for audio_file, result in zip(audio_files, results, strict=True):
        print(f"\n--- {audio_file} ---")
        print(f"Transcription: {result.text}")


def list_languages_command(args: argparse.Namespace) -> None:
    """Handle list languages command."""
    from indic_speak_ai.asr.config import get_supported_languages
    print("Supported languages:")
    for lang in get_supported_languages():
        print(f"  {lang}")


def main() -> None:
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="indic-speak-ai",
        description="IndicSpeak AI - Indic Language Speech Recognition",
    )
    parser.add_argument("--version", action="version", version="%(prog)s 0.1.0")

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Transcribe command
    transcribe_parser = subparsers.add_parser("transcribe", help="Transcribe audio file")
    transcribe_parser.add_argument("audio", type=Path, help="Path to audio file")
    transcribe_parser.add_argument(
        "-l", "--language",
        default="telugu",
        choices=["telugu", "hindi", "tamil", "marathi", "gujarati", "bengali", "kannada", "malayalam", "odia", "punjabi"],
        help="Language code (default: telugu)"
    )
    transcribe_parser.add_argument("--no-pipeline", action="store_true", help="Use manual inference instead of pipeline")
    transcribe_parser.add_argument("--timestamps", action="store_true", help="Return timestamps")
    transcribe_parser.set_defaults(func=transcribe_command)

    # Batch transcribe command
    batch_parser = subparsers.add_parser("batch", help="Batch transcribe multiple audio files")
    batch_parser.add_argument("audio_files", nargs="+", type=Path, help="Paths to audio files")
    batch_parser.add_argument(
        "-l", "--language",
        default="telugu",
        choices=["telugu", "hindi", "tamil", "marathi", "gujarati", "bengali", "kannada", "malayalam", "odia", "punjabi"],
        help="Language code (default: telugu)"
    )
    batch_parser.add_argument("--no-pipeline", action="store_true", help="Use manual inference")
    batch_parser.set_defaults(func=batch_transcribe_command)

    # List languages command
    list_parser = subparsers.add_parser("languages", help="List supported languages")
    list_parser.set_defaults(func=list_languages_command)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

