#!/usr/bin/env python3
"""
Generate speech and play it through the local audio device in real time.

Requires the ``sounddevice`` package (install with ``pip install 'openai[voice]'``).

Usage:
    python scripts/play_speech.py "Hello, how are you today?"
    python scripts/play_speech.py "Bonjour!" --voice nova --model tts-1-hd
    python scripts/play_speech.py --help
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.audio_processing.playback import play_speech
from src.audio_processing.text_to_speech import AVAILABLE_VOICES

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate and play speech in real time using OpenAI TTS.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "text",
        help="Text to convert to speech and play.",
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

    play_speech(
        args.text,
        api_key=args.api_key,
        model=args.model,
        voice=args.voice,
        speed=args.speed,
    )


if __name__ == "__main__":
    main()
