from pydantic import BaseModel, Field
from typing import List

class SubtitleSegment(BaseModel):
    """
    Represents a single subtitle segment.
    """
    index: int = Field(..., description="The sequential index of the subtitle segment.")
    start: float = Field(..., description="Start time of the segment in seconds.")
    end: float = Field(..., description="End time of the segment in seconds.")
    text: str = Field(..., description="The text content of the segment.")

class TranscriptionResult(BaseModel):
    """
    Represents the full result of a transcription process.
    """
    language: str = Field(..., description="Detected language of the audio.")
    segments: List[SubtitleSegment] = Field(..., description="List of transcribed subtitle segments.")
    segments.")
