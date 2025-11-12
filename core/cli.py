# subtitle_translator/core/cli.py
import click
import os

from subtitle_translator.core.processor import SubtitleProcessor
from subtitle_translator.backends.asr_faster_whisper import FasterWhisperASR
from subtitle_translator.backends.llm_openai import OpenAILLM

@click.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--target-lang', '-t', required=True, help='The target language for translation (e.g., "Chinese", "English").')
@click.option('--output-dir', '-o', default='.', type=click.Path(file_okay=False, writable=True), help='Directory to save the output SRT files.')
@click.option('--asr-model', default='base', help='Whisper model size for ASR (e.g., "base", "small", "medium").')
@click.option('--llm-model', default='gpt-4.1-mini', help='LLM model name for translation (e.g., "gpt-4.1-mini").')
@click.option('--api-key', help='API key for the LLM service. Defaults to OPENAI_API_KEY environment variable.')
def main(input_file, target_lang, output_dir, asr_model, llm_model, api_key):
    """
    Automatic Subtitle Generator and Translator CLI.
    
    INPUT_FILE: Path to the video or audio file to process.
    """
    try:
        # Ensure output directory exists
        os.makedirs(output_dir, exist_ok=True)

        # Initialize Backends
        asr_backend = FasterWhisperASR(model_size=asr_model)
        llm_backend = OpenAILLM(api_key=api_key, model=llm_model)

        # Initialize Processor
        processor = SubtitleProcessor(asr_backend, llm_backend)

        # Process File
        result_message = processor.process_file(
            input_file=input_file,
            target_lang=target_lang,
            output_dir=output_dir,
            # Pass additional kwargs to backends if needed
        )
        
        click.echo(click.style("\n--- SUCCESS ---", fg='green'))
        click.echo(result_message)

    except Exception as e:
        click.echo(click.style(f"\n--- ERROR ---", fg='red'))
        click.echo(f"An error occurred: {e}")
        exit(1)

if __name__ == '__main__':
    main()
