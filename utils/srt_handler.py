# subtitle_translator/utils/srt_handler.py
from typing import List
from datetime import timedelta

from subtitle_translator.utils.data_models import SubtitleSegment

def format_time(seconds: float) -> str:
    """
    Formats a time in seconds to the SRT time format (HH:MM:SS,mmm).
    """
    td = timedelta(seconds=seconds)
    hours, remainder = divmod(td.seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    milliseconds = td.microseconds // 1000
    return f"{hours:02}:{minutes:02}:{seconds:02},{milliseconds:03}"

def segments_to_srt(segments: List[SubtitleSegment]) -> str:
    """
    Converts a list of SubtitleSegment objects into a standard SRT file string.
    """
    srt_content = []
    for segment in segments:
        start_time = format_time(segment.start)
        end_time = format_time(segment.end)
        
        srt_block = (
            f"{segment.index}\n"
            f"{start_time} --> {end_time}\n"
            f"{segment.text}\n"
        )
        srt_content.append(srt_block)
        
    return "\n".join(srt_content).strip()
