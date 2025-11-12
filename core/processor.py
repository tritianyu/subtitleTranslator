# subtitle_translator/core/processor.py
import os
from typing import Type

from subtitle_translator.backends.asr_interface import ASRInterface
from subtitle_translator.backends.llm_interface import LLMInterface
from subtitle_translator.utils.data_models import TranscriptionResult
from subtitle_translator.utils.audio_extractor import extract_audio
from subtitle_translator.utils.srt_handler import segments_to_srt

class SubtitleProcessor:
    """
    Core class to orchestrate the ASR and Translation process.
    """
    def __init__(self, asr_backend: ASRInterface, llm_backend: LLMInterface):
        self.asr_backend = asr_backend
        self.llm_backend = llm_backend

    def process_file(self, input_file: str, target_lang: str, output_dir: str = ".", **kwargs) -> str:
        """
        Performs ASR and translation on an input video/audio file.

        Args:
            input_file: Path to the input video or audio file.
            target_lang: The language to translate the subtitles to.
            output_dir: Directory to save the output SRT files.
            **kwargs: Additional arguments passed to backends.

        Returns:
            A string indicating the path to the generated SRT files.
        """
        print(f"Starting processing for file: {input_file}")
        base_name = os.path.splitext(os.path.basename(input_file))[0]
        
        # 1. Audio Extraction (if video)
        audio_path = input_file
        if input_file.lower().endswith(('.mp4', '.mkv', '.avi', '.mov')):
            temp_audio_path = os.path.join(output_dir, f"{base_name}_temp_audio.wav")
            print(f"Extracting audio to: {temp_audio_path}")
            audio_path = extract_audio(input_file, temp_audio_path)

        # 2. ASR Transcription
        print("Starting ASR transcription...")
        transcription_result: TranscriptionResult = self.asr_backend.transcribe(audio_path, **kwargs)
        print(f"ASR completed. Detected language: {transcription_result.language}")

        # Save original SRT
        original_srt_content = segments_to_srt(transcription_result.segments)
        original_srt_path = os.path.join(output_dir, f"{base_name}_original.srt")
        with open(original_srt_path, "w", encoding="utf-8") as f:
            f.write(original_srt_content)
        print(f"Original SRT saved to: {original_srt_path}")

        # 3. Translation
        print(f"Starting translation to {target_lang}...")
        translated_segments = self.llm_backend.translate_segments(
            transcription_result.segments, 
            target_lang, 
            **kwargs
        )
        print("Translation completed.")

        # 4. Save Translated SRT
        translated_srt_content = segments_to_srt(translated_segments)
        translated_srt_path = os.path.join(output_dir, f"{base_name}_{target_lang}.srt")
        with open(translated_srt_path, "w", encoding="utf-8") as f:
            f.write(translated_srt_content)
        print(f"Translated SRT saved to: {translated_srt_path}")

        # 5. Cleanup
        if audio_path != input_file and os.path.exists(audio_path):
            os.remove(audio_path)
            print(f"Cleaned up temporary audio file: {audio_path}")

        return f"Successfully generated original SRT at {original_srt_path} and translated SRT at {translated_srt_path}"
