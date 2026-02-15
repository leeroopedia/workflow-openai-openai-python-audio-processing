#!/usr/bin/env python3
"""
Translate non-English audio to English text using the OpenAI Whisper API.

Usage:
    python scripts/translate.py audio_french.mp3
    python scripts/translate.py audio_german.wav --format text
    python scripts/translate.py --help
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.audio_processing.client import create_client
from src.audio_processing.translation import translate_audio

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Translate non-English audio to English text using OpenAI.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "audio_file",
        help="Path to the non-English audio file to translate.",
    )
    parser.add_argument(
        "--model", "-m",
        default="whisper-1",
        help="Translation model (default: whisper-1).",
    )
    parser.add_argument(
        "--prompt",
        default=None,
        help="Optional text to guide the model's style.",
    )
    parser.add_argument(
        "--temperature", "-t",
        type=float,
        default=0.0,
        help="Sampling temperature from 0.0 to 1.0 (default: 0.0).",
    )
    parser.add_argument(
        "--format",
        default="json",
        choices=["json", "text", "srt", "verbose_json", "vtt"],
        dest="response_format",
        help="Output format (default: json).",
    )
    parser.add_argument(
        "--api-key",
        default=None,
        help="OpenAI API key (default: OPENAI_API_KEY env var).",
    )

    args = parser.parse_args()

    client = create_client(api_key=args.api_key)

    text = translate_audio(
        client,
        args.audio_file,
        model=args.model,
        prompt=args.prompt,
        temperature=args.temperature,
        response_format=args.response_format,
    )

    print(text)


if __name__ == "__main__":
    main()
