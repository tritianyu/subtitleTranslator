_# subtitle_translator/backends/llm_interface.py
from abc import ABC, abstractmethod
from typing import List, Any

from subtitle_translator.utils.data_models import SubtitleSegment

class LLMInterface(ABC):
    """
    Abstract Base Class for a Large Language Model (LLM) translation backend.
    """

    @abstractmethod
    def translate_segments(self, segments: List[SubtitleSegment], target_lang: str, **kwargs: Any) -> List[SubtitleSegment]:
        """
        Translates a list of subtitle segments to the target language.

        Args:
            segments: A list of SubtitleSegment objects to be translated.
            target_lang: The target language for translation (e.g., "Chinese", "English").
            **kwargs: Additional keyword arguments for the backend (e.g., model_name, api_key).

        Returns:
            A new list of SubtitleSegment objects with the translated text.
        """
        pass
