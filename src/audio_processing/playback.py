"""
Audio playback helpers using the OpenAI LocalAudioPlayer.

Provides streaming TTS playback with minimal latency by using the
``pcm`` output format and the ``LocalAudioPlayer`` helper from the
OpenAI SDK.

Note:
    Requires the ``sounddevice`` package. Install via::

        pip install 'openai[voice]'
"""

from __future__ import annotations

import asyncio
import logging
from typing import Optional

from openai import AsyncOpenAI

logger = logging.getLogger(__name__)


async def stream_and_play(
    client: AsyncOpenAI,
    text: str,
    *,
    model: str = "tts-1",
    voice: str = "alloy",
    speed: float = 1.0,
    instructions: Optional[str] = None,
) -> None:
    """Generate speech and play it through the local audio device in real time.

    Uses PCM format and the ``LocalAudioPlayer`` helper for low-latency
    streaming playback.

    Args:
        client: An initialized :class:`openai.AsyncOpenAI` client.
        text: The text to synthesize.
        model: TTS model.
        voice: Voice selection.
        speed: Playback speed from 0.25 to 4.0.
        instructions: Optional voice style instructions (not supported on tts-1/tts-1-hd).

    Raises:
        ImportError: If ``sounddevice`` is not installed.
        openai.APIError: If the API request fails.
    """
    try:
        from openai.helpers import LocalAudioPlayer
    except ImportError:
        raise ImportError(
            "Audio playback requires the 'sounddevice' package. "
            "Install it with: pip install 'openai[voice]'"
        )

    logger.info("Streaming speech playback: model=%s, voice=%s", model, voice)

    kwargs: dict = {
        "model": model,
        "voice": voice,
        "response_format": "pcm",
        "input": text,
        "speed": speed,
    }
    if instructions is not None:
        kwargs["instructions"] = instructions

    async with client.audio.speech.with_streaming_response.create(**kwargs) as response:
        await LocalAudioPlayer().play(response)

    logger.info("Playback complete")


def play_speech(
    text: str,
    *,
    api_key: Optional[str] = None,
    model: str = "tts-1",
    voice: str = "alloy",
    speed: float = 1.0,
) -> None:
    """Convenience wrapper to generate and play speech synchronously.

    Creates an async client internally and runs the streaming playback loop.

    Args:
        text: The text to synthesize.
        api_key: OpenAI API key. Falls back to ``OPENAI_API_KEY`` env var.
        model: TTS model.
        voice: Voice selection.
        speed: Playback speed from 0.25 to 4.0.
    """
    client = AsyncOpenAI(api_key=api_key)
    asyncio.run(stream_and_play(client, text, model=model, voice=voice, speed=speed))
