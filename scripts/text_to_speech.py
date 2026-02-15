#!/usr/bin/env python3
"""
Generate spoken audio from text using the OpenAI TTS API.

Usage:
    python scripts/text_to_speech.py "Hello, world!"
    python scripts/text_to_speech.py "Hello!" --voice echo --model tts-1-hd
    python scripts/text_to_speech.py "Hello!" --output output/greeting.wav --format wav
    python scripts/text_to_speech.py --help
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

# Allow running as a script from the project root
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.audio_processing.client import create_client
from src.audio_processing.text_to_speech import stream_speech_to_file, AVAILABLE_VOICES

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate spoken audio from text using OpenAI TTS.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "text",
        help="Text to convert to speech (max 4096 characters).",
    )
    parser.add_argument(
        "--output", "-o",
        default="output/speech.mp3",
        help="Output file path (default: output/speech.mp3).",
    )
    parser.add_argument(
        "--model", "-m",
        default="tts-1",
        choices=["tts-1", "tts-1-hd", "gpt-4o-mini-tts"],
        help="TTS model to use (default: tts-1).",
    )
    parser.add_argument(
        "--voice", "-v",
        default="alloy",
        choices=AVAILABLE_VOICES,
        help="Voice to use (default: alloy).",
    )
    parser.add_argument(
        "--format", "-f",
        default="mp3",
        choices=["mp3", "opus", "aac", "flac", "wav", "pcm"],
        dest="response_format",
        help="Audio output format (default: mp3).",
    )
    parser.add_argument(
        "--speed", "-s",
        type=float,
        default=1.0,
        help="Playback speed from 0.25 to 4.0 (default: 1.0).",
    )
    parser.add_argument(
        "--api-key",
        default=None,
        help="OpenAI API key (default: OPENAI_API_KEY env var).",
    )

    args = parser.parse_args()

    client = create_client(api_key=args.api_key)

    output_path = stream_speech_to_file(
        client,
        args.text,
        output_path=args.output,
        model=args.model,
        voice=args.voice,
        response_format=args.response_format,
        speed=args.speed,
    )

    logger.info("Done — audio saved to %s", output_path)


if __name__ == "__main__":
    main()
