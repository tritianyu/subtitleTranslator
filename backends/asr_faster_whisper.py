# subtitle_translator/backends/asr_faster_whisper.py
from typing import Any
from faster_whisper import WhisperModel
from tqdm import tqdm

from subtitle_translator.backends.asr_interface import ASRInterface
from subtitle_translator.utils.data_models import SubtitleSegment, TranscriptionResult

class FasterWhisperASR(ASRInterface):
    """
    ASR backend implementation using the faster-whisper library.
    """

    def __init__(self, model_size: str = "base", device: str = "cpu", compute_type: str = "int8"):
        """
        Initializes the FasterWhisperASR backend.

        Args:
            model_size: The size of the Whisper model to use (e.g., "base", "small", "medium", "large").
            device: The device to run the model on (e.g., "cpu", "cuda").
            compute_type: The compute type for the model (e.g., "int8", "float16").
        """
        # Note: In a real-world scenario, model loading should be optimized or lazy-loaded.
        # For this project, we'll assume a small model is loaded on init.
        self.model = WhisperModel(model_size, device=device, compute_type=compute_type)

    def transcribe(self, audio_path: str, **kwargs: Any) -> TranscriptionResult:
        """
        Transcribes an audio file using the faster-whisper model.

        Args:
            audio_path: The path to the audio file.
            **kwargs: Additional arguments for transcription (e.g., language).

        Returns:
            A TranscriptionResult object.
        """
        # faster-whisper returns a generator of segments
        segments_generator, info = self.model.transcribe(audio_path, **kwargs)

        subtitle_segments = []
        for i, segment in enumerate(segments_generator):
            subtitle_segments.append(
                SubtitleSegment(
                    index=i + 1,
                    start=segment.start,
                    end=segment.end,
                    text=segment.text.strip(),
                )
            )

        return TranscriptionResult(
            language=info.language,
            segments=subtitle_segments,
        )
