# Subtitle Translator CLI

A modular command-line interface (CLI) tool for automatic subtitle generation (ASR) and large language model (LLM) based translation.

This project is designed with a focus on **modularity**, allowing users to easily swap out the ASR and LLM backends to use local models or various commercial APIs that adhere to the OpenAI API specification.

## ✨ Features

*   **Automatic Subtitle Generation (ASR):** Uses `faster-whisper` for fast and accurate transcription of video and audio files.
*   **LLM-Powered Translation:** Translates generated subtitles using any OpenAI-compatible API (e.g., OpenAI GPT, Gemini, self-hosted models).
*   **Modular Backend Design:** Easily integrate new ASR or LLM services by implementing simple Python interfaces.
*   **Command-Line Interface:** Simple and powerful CLI for quick processing.
*   **SRT Output:** Generates standard `.srt` subtitle files for both the original transcription and the translation.

## 🚀 Installation

### Prerequisites

1.  **Python 3.8+**
2.  **FFmpeg:** Required for audio extraction from video files.

### Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/subtitle-translator.git
    cd subtitle-translator
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Install the CLI tool:**
    ```bash
    pip install .
    ```
    This command installs the project and makes the `subtrans` command available globally.

## 💡 Usage

The main command is `subtrans`.

### Example

To transcribe a video file (`video.mp4`) and translate the subtitles to Chinese:

```bash
subtrans video.mp4 -t Chinese --llm-model gpt-4.1-mini
```

### Command Options

| Option | Short | Description | Required | Default |
| :--- | :--- | :--- | :--- | :--- |
| `INPUT_FILE` | - | Path to the video or audio file to process. | Yes | - |
| `--target-lang` | `-t` | The target language for translation (e.g., "Chinese", "English"). | Yes | - |
| `--output-dir` | `-o` | Directory to save the output SRT files. | No | `.` (current directory) |
| `--asr-model` | - | Whisper model size for ASR (e.g., "base", "small", "medium"). | No | `base` |
| `--llm-model` | - | LLM model name for translation (e.g., "gpt-4.1-mini"). | No | `gpt-4.1-mini` |
| `--api-key` | - | API key for the LLM service. Overrides `OPENAI_API_KEY` environment variable. | No | `OPENAI_API_KEY` |

## ⚙️ Configuration

### LLM API Key

The tool uses the `openai` Python client, which is compatible with many LLM providers. You must set your API key either:

1.  As an environment variable (Recommended):
    ```bash
    export OPENAI_API_KEY="YOUR_API_KEY"
    ```
2.  By passing it directly via the `--api-key` option.

### ASR Model

The ASR backend uses `faster-whisper`. You can change the model size using the `--asr-model` option. Smaller models are faster but less accurate.

## 🏗️ Project Structure

```
subtitle_translator/
├── core/                  # Main application logic (CLI, Processor)
├── backends/              # Modular ASR and LLM interfaces and implementations
│   ├── asr_interface.py   # ASR Abstract Base Class
│   ├── llm_interface.py   # LLM Abstract Base Class
│   ├── asr_faster_whisper.py # Concrete ASR implementation
│   └── llm_openai.py      # Concrete LLM implementation (OpenAI-compatible)
├── utils/                 # Utility functions (data models, audio extraction, SRT handling)
├── requirements.txt       # Python dependencies
└── setup.py               # Installation script
```

## 🤝 Contributing

We welcome contributions! If you have a new ASR or LLM backend you'd like to integrate, please follow these steps:

1.  Implement the `ASRInterface` or `LLMInterface` in a new file in the `backends/` directory.
2.  Update the `subtrans` CLI to allow selecting your new backend.
3.  Submit a Pull Request!

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
