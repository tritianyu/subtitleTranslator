# subtitle_translator/backends/llm_openai.py
import os
from typing import List, Any
from openai import OpenAI
from tqdm import tqdm

from subtitle_translator.backends.llm_interface import LLMInterface
from subtitle_translator.utils.data_models import SubtitleSegment

class OpenAILLM(LLMInterface):
    """
    LLM translation backend using the OpenAI API.
    """

    def __init__(self, api_key: str = None, model: str = "gpt-4.1-mini"):
        """
        Initializes the OpenAILLM backend.

        Args:
            api_key: The OpenAI API key. If not provided, it will be read from the OPENAI_API_KEY environment variable.
            model: The name of the model to use for translation.
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key not provided or found in environment variables.")
        self.client = OpenAI(api_key=self.api_key)
        self.model = model

    def translate_segments(self, segments: List[SubtitleSegment], target_lang: str, **kwargs: Any) -> List[SubtitleSegment]:
        """
        Translates a list of subtitle segments using the OpenAI API.

        Args:
            segments: A list of SubtitleSegment objects.
            target_lang: The target language.
            **kwargs: Additional arguments (e.g., batch_size).

        Returns:
            A new list of translated SubtitleSegment objects.
        """
        batch_size = kwargs.get("batch_size", 10)  # Translate 10 segments at a time
        translated_segments = []

        for i in tqdm(range(0, len(segments), batch_size), desc="Translating segments"):
            batch = segments[i:i + batch_size]
            prompts = [f"Translate the following text to {target_lang}: \"{seg.text}\"" for seg in batch]
            
            # Create a single prompt for the batch to reduce API calls
            combined_prompt = "\n".join(prompts)
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a subtitle translator. Translate the given text to the specified language. Only output the translated text, without any additional explanations or context."},
                    {"role": "user", "content": combined_prompt}
                ]
            )
            
            translations = response.choices[0].message.content.strip().split('\n')

            if len(translations) != len(batch):
                # Fallback to individual translation if batching fails
                for seg in batch:
                    individual_prompt = f"Translate the following text to {target_lang}: \"{seg.text}\""
                    individual_response = self.client.chat.completions.create(
                        model=self.model,
                        messages=[
                            {"role": "system", "content": "You are a subtitle translator. Translate the given text to the specified language. Only output the translated text, without any additional explanations or context."},
                            {"role": "user", "content": individual_prompt}
                        ]
                    )
                    translated_text = individual_response.choices[0].message.content.strip()
                    translated_segments.append(SubtitleSegment(index=seg.index, start=seg.start, end=seg.end, text=translated_text))
            else:
                 for seg, translated_text in zip(batch, translations):
                    translated_segments.append(SubtitleSegment(index=seg.index, start=seg.start, end=seg.end, text=translated_text))

        return translated_segments
