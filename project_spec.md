# Project Specification: Modular Subtitle Generator and Translator

## 1. Project Goal
To create a Python command-line interface (CLI) tool that automatically generates subtitles from video/audio files (ASR) and translates them using a large language model (LLM), with a focus on **modularity** and **backend-agnostic design** via an OpenAI-compatible interface. The final project will be uploaded to GitHub.

## 2. Core Requirements
*   **Language:** Python.
*   **Interface:** Command-Line Interface (CLI). No GUI required.
*   **ASR Backend:** Must be swappable. Initial implementation will use a local, open-source model (e.g., Whisper).
*   **Translation Backend:** Must be swappable. Initial implementation will use a simple mock or a direct commercial API (e.g., OpenAI, Gemini).
*   **Modularity:** Both ASR and Translation components must adhere to a common interface, allowing users to easily configure and switch between local models and commercial APIs.

## 3. Proposed Project Structure

```
subtitle_translator/
├── core/
│   ├── __init__.py
│   ├── cli.py             # Main entry point and CLI logic (using argparse or click)
│   ├── processor.py       # Core orchestration logic (handles file I/O, ASR, Translation)
│   └── config.py          # Configuration loading and management
├── backends/
│   ├── __init__.py
│   ├── asr_interface.py   # Abstract Base Class (ABC) for ASR backends
│   ├── llm_interface.py   # Abstract Base Class (ABC) for LLM translation backends
│   ├── asr_whisper.py     # Concrete ASR implementation using local Whisper
│   ├── llm_openai.py      # Concrete LLM implementation using OpenAI-compatible API
│   └── llm_mock.py        # Mock LLM for testing/placeholder
├── utils/
│   ├── __init__.py
│   └── srt_handler.py     # Utility for reading/writing/manipulating SRT files
├── requirements.txt
├── setup.py
└── README.md
```

## 4. Technical Specifications

### 4.1. ASR Interface (`backends/asr_interface.py`)

This will define the contract for all ASR backends.

| Method | Description | Input | Output |
| :--- | :--- | :--- | :--- |
| `transcribe(audio_path: str, **kwargs)` | Transcribes an audio file and returns structured subtitle data. | `audio_path` (str), `**kwargs` (language, model_size, etc.) | `List[SubtitleSegment]` (A list of dictionaries or objects containing `start`, `end`, `text`) |

**Initial Implementation (`backends/asr_whisper.py`):**
Uses the `whisper` library (or a wrapper like `faster-whisper`) to perform local transcription.

### 4.2. LLM Translation Interface (`backends/llm_interface.py`)

This will define the contract for all LLM translation backends. The interface will mimic the structure of a chat completion request, but simplified for translation.

| Method | Description | Input | Output |
| :--- | :--- | :--- | :--- |
| `translate(text: str, target_lang: str, **kwargs)` | Translates a single block of text. | `text` (str), `target_lang` (str), `**kwargs` (model_name, api_key, etc.) | `str` (Translated text) |
| `batch_translate(segments: List[SubtitleSegment], target_lang: str, **kwargs)` | Translates a list of subtitle segments, potentially optimizing for API calls. | `segments` (List[SubtitleSegment]), `target_lang` (str), `**kwargs` | `List[SubtitleSegment]` (Translated segments) |

**Initial Implementation (`backends/llm_openai.py`):**
Uses the `openai` Python client, which is compatible with many other LLM APIs (e.g., Gemini, self-hosted models) that follow the OpenAI API specification.

### 4.3. Data Structure

A simple `SubtitleSegment` class or dictionary will be used to pass data between components:

```python
class SubtitleSegment:
    def __init__(self, index: int, start: float, end: float, text: str):
        self.index = index
        self.start = start
        self.end = end
        self.text = text
```

## 5. Next Steps
1.  Set up the project directory and `requirements.txt`.
2.  Implement the abstract interfaces (`asr_interface.py`, `llm_interface.py`).
3.  Implement the concrete ASR backend (`asr_whisper.py`).
4.  Implement the concrete LLM backend (`llm_openai.py`).
5.  Develop the core logic and CLI.
