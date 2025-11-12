# subtitle_translator/backends/asr_interface.py
from abc import ABC, abstractmethod
from typing import Any

from subtitle_translator.utils.data_models import TranscriptionResult

class ASRInterface(ABC):
    """
    Abstract Base Class for an Automatic Speech Recognition (ASR) backend.
    """

    @abstractmethod
    def transcribe(self, audio_path: str, **kwargs: Any) -> TranscriptionResult:
        """
        Transcribes an audio file and returns the transcription result.

        Args:
            audio_path: The path to the audio file to be transcribed.
            **kwargs: Additional keyword arguments for the backend (e.g., language, model_size).

        Returns:
            A TranscriptionResult object containing the language and a list of subtitle segments.
        """
        pass
