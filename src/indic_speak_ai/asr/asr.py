"""ASR Model for Indic Language Speech Recognition."""

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any

import numpy as np
import torch
from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor, pipeline

from .config import LANGUAGE_CONFIGS, LanguageConfig

if TYPE_CHECKING:
    from transformers import Pipeline


@dataclass
class ASRResult:
    """Result of ASR transcription."""

    text: str
    confidence: float
    language: str
    model_name: str


class ASRModel:
    """ASR Model wrapper for wav2vec2-based Indic ASR models."""

    def __init__(
        self,
        language: str = "telugu",
        model_id: str | None = None,
        use_pipeline: bool = True,
        device: str | None = None,
    ):
        """
        Initialize ASR Model.

        Args:
            language: Language code (telugu, hindi, etc.)
            model_id: Custom model ID from Hugging Face Hub
            use_pipeline: Use HF pipeline for simpler inference
            device: Device to run on (cuda, cpu, mps)
        """
        self.language = language.lower()
        self.config: LanguageConfig = LANGUAGE_CONFIGS.get(self.language)  # type: ignore[assignment]
        if not self.config:
            raise ValueError(f"Unsupported language: {language}. Supported: {list(LANGUAGE_CONFIGS.keys())}")

        self.model_id = model_id or self.config["model_id"]
        self.use_pipeline = use_pipeline
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")

        if self.use_pipeline:
            self.pipe: Pipeline = pipeline(  # type: ignore[call-overload]
                "automatic-speech-recognition",
                model=self.model_id,
                device=0 if self.device == "cuda" else -1,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
            )
        else:
            self.processor = Wav2Vec2Processor.from_pretrained(self.model_id)  # type: ignore[arg-type]
            self.model = Wav2Vec2ForCTC.from_pretrained(self.model_id).to(self.device)  # type: ignore[arg-type]
            self.model.eval()

    def transcribe(
        self,
        audio_input: str | Path | np.ndarray | torch.Tensor,
        return_timestamps: bool = False,
    ) -> ASRResult:
        """
        Transcribe audio to text.

        Args:
            audio_input: Path to audio file or audio array
            return_timestamps: Return timestamp information

        Returns:
            ASRResult with transcribed text
        """

        # Load audio if path provided
        if isinstance(audio_input, (str, Path)):
            import librosa
            audio, sr = librosa.load(audio_input, sr=self.config["sample_rate"])  # type: ignore[index]
            audio_input = audio
        elif isinstance(audio_input, torch.Tensor):
            audio_input = audio_input.numpy()

        if self.use_pipeline:
            # Only pass return_timestamps if explicitly requested
            pipe_kwargs: dict[str, str] = {}
            if return_timestamps:
                pipe_kwargs["return_timestamps"] = "char"
            result = self.pipe(audio_input, **pipe_kwargs)
            text = result["text"] if isinstance(result, dict) else result  # type: ignore[index]
            confidence = 1.0
        else:
            inputs = self.processor(
                audio_input,
                sampling_rate=self.config["sample_rate"],  # type: ignore[index]
                return_tensors="pt",
                padding=True,
            )
            inputs = {k: v.to(self.device) for k, v in inputs.items()}

            with torch.no_grad():
                logits = self.model(**inputs).logits

            predicted_ids = torch.argmax(logits, dim=-1)
            text = self.processor.batch_decode(predicted_ids)[0]
            confidence = 1.0

        return ASRResult(
            text=text.strip(),
            confidence=confidence,
            language=self.config["language_code"],  # type: ignore[index]
            model_name=self.model_id,
        )

    def transcribe_batch(self, audio_files: list[str | Path] | Sequence[str | Path]) -> list[ASRResult]:
        """Transcribe multiple audio files."""
        return [self.transcribe(f) for f in audio_files]


def load_asr_model(language: str = "telugu", **kwargs: Any) -> ASRModel:
    """Factory function to load ASR model."""
    return ASRModel(language=language, **kwargs)  # type: ignore[arg-type]

