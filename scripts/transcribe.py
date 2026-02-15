#!/usr/bin/env python3
"""
Transcribe an audio file to text using the OpenAI Whisper API.

Usage:
    python scripts/transcribe.py audio.mp3
    python scripts/transcribe.py audio.mp3 --language en --model gpt-4o-transcribe
    python scripts/transcribe.py audio.mp3 --verbose
    python scripts/transcribe.py --help
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.audio_processing.client import create_client
from src.audio_processing.transcription import transcribe_audio, transcribe_audio_verbose

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Transcribe an audio file to text using OpenAI.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "audio_file",
        help="Path to the audio file to transcribe.",
    )
    parser.add_argument(
        "--model", "-m",
        default="whisper-1",
        help="Transcription model (default: whisper-1).",
    )
    parser.add_argument(
        "--language", "-l",
        default=None,
        help="ISO-639-1 language code (e.g., 'en', 'fr'). Auto-detected if omitted.",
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
        "--verbose",
        action="store_true",
        help="Return verbose JSON with timestamps and metadata.",
    )
    parser.add_argument(
        "--api-key",
        default=None,
        help="OpenAI API key (default: OPENAI_API_KEY env var).",
    )

    args = parser.parse_args()

    client = create_client(api_key=args.api_key)

    if args.verbose:
        result = transcribe_audio_verbose(
            client,
            args.audio_file,
            model=args.model,
            language=args.language,
            prompt=args.prompt,
            temperature=args.temperature,
        )
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        text = transcribe_audio(
            client,
            args.audio_file,
            model=args.model,
            language=args.language,
            prompt=args.prompt,
            temperature=args.temperature,
        )
        print(text)


if __name__ == "__main__":
    main()
