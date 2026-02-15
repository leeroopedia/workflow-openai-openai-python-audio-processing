#!/usr/bin/env python3
"""
Run the full audio processing pipeline: TTS -> Transcribe -> Translate.

Demonstrates the complete workflow by generating speech from text,
transcribing it back to text, and (optionally) translating it.

Usage:
    python scripts/full_pipeline.py "The quick brown fox jumped over the lazy dogs."
    python scripts/full_pipeline.py "Hello world" --voice echo --output output/demo.mp3
    python scripts/full_pipeline.py --help
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.audio_processing.client import create_client
from src.audio_processing.text_to_speech import stream_speech_to_file
from src.audio_processing.transcription import transcribe_audio
from src.audio_processing.translation import translate_audio

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Full audio pipeline: TTS → Transcription → Translation.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "text",
        help="Text to process through the full pipeline.",
    )
    parser.add_argument(
        "--output", "-o",
        default="output/pipeline_speech.mp3",
        help="Output audio file path (default: output/pipeline_speech.mp3).",
    )
    parser.add_argument(
        "--model", "-m",
        default="tts-1",
        help="TTS model (default: tts-1).",
    )
    parser.add_argument(
        "--voice", "-v",
        default="alloy",
        help="TTS voice (default: alloy).",
    )
    parser.add_argument(
        "--skip-translate",
        action="store_true",
        help="Skip the translation step.",
    )
    parser.add_argument(
        "--api-key",
        default=None,
        help="OpenAI API key (default: OPENAI_API_KEY env var).",
    )

    args = parser.parse_args()

    client = create_client(api_key=args.api_key)

    # Step 1: Text to Speech
    logger.info("=== Step 1: Text to Speech ===")
    audio_path = stream_speech_to_file(
        client,
        args.text,
        output_path=args.output,
        model=args.model,
        voice=args.voice,
    )
    print(f"[TTS] Audio saved to: {audio_path}")

    # Step 2: Transcription
    logger.info("=== Step 2: Transcription ===")
    transcribed = transcribe_audio(client, audio_path)
    print(f"[Transcription] {transcribed}")

    # Step 3: Translation (optional)
    if not args.skip_translate:
        logger.info("=== Step 3: Translation ===")
        translated = translate_audio(client, audio_path)
        print(f"[Translation] {translated}")

    logger.info("=== Pipeline complete ===")


if __name__ == "__main__":
    main()
