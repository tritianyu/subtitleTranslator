# subtitle_translator/utils/audio_extractor.py
import os
import ffmpeg

def extract_audio(video_path: str, output_path: str) -> str:
    """
    Extracts audio from a video file and saves it as a WAV file.

    Args:
        video_path: Path to the input video file.
        output_path: Path to save the output audio file (must be .wav).

    Returns:
        The path to the extracted audio file.
    """
    try:
        (
            ffmpeg
            .input(video_path)
            .output(output_path, acodec='pcm_s16le', ar='16000', ac='1')
            .run(overwrite_output=True, quiet=True)
        )
        return output_path
    except ffmpeg.Error as e:
        print(f"Error during audio extraction: {e.stderr.decode('utf8')}")
        raise
