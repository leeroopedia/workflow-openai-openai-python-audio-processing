"""
Text-to-speech generation using the OpenAI Audio API.

Supports both file-based output (``stream_speech_to_file``) and in-memory
binary responses (``synthesize_speech``).
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional, Union

from openai import OpenAI

logger = logging.getLogger(__name__)

# Voices available for TTS
AVAILABLE_VOICES = [
    "alloy", "ash", "ballad", "coral", "echo",
    "fable", "onyx", "nova", "sage", "shimmer",
    "verse", "marin", "cedar",
]

# Supported output formats
SUPPORTED_FORMATS = ["mp3", "opus", "aac", "flac", "wav", "pcm"]


def synthesize_speech(
    client: OpenAI,
    text: str,
    *,
    model: str = "tts-1",
    voice: str = "alloy",
    response_format: str = "mp3",
    speed: float = 1.0,
    instructions: Optional[str] = None,
) -> bytes:
    """Generate speech audio from text and return raw bytes.

    Args:
        client: An initialized :class:`openai.OpenAI` client.
        text: The text to synthesize (max 4096 characters).
        model: TTS model — ``"tts-1"`` (fast) or ``"tts-1-hd"`` (quality).
        voice: Voice selection (e.g. ``"alloy"``, ``"echo"``).
        response_format: Audio format (``"mp3"``, ``"wav"``, ``"pcm"``, etc.).
        speed: Playback speed from 0.25 to 4.0.
        instructions: Optional voice style instructions (not supported on tts-1/tts-1-hd).

    Returns:
        Raw audio bytes in the requested format.

    Raises:
        openai.APIError: If the API request fails.
        ValueError: If *text* exceeds 4096 characters.
    """
    if len(text) > 4096:
        raise ValueError(f"Input text length {len(text)} exceeds the 4096-character limit")

    logger.info("Generating speech: model=%s, voice=%s, format=%s", model, voice, response_format)

    kwargs: dict = {
        "input": text,
        "model": model,
        "voice": voice,
        "response_format": response_format,
        "speed": speed,
    }
    if instructions is not None:
        kwargs["instructions"] = instructions

    response = client.audio.speech.create(**kwargs)
    audio_bytes = response.content
    logger.info("Generated %d bytes of audio", len(audio_bytes))
    return audio_bytes


def stream_speech_to_file(
    client: OpenAI,
    text: str,
    output_path: Union[str, Path],
    *,
    model: str = "tts-1",
    voice: str = "alloy",
    response_format: str = "mp3",
    speed: float = 1.0,
    instructions: Optional[str] = None,
) -> Path:
    """Generate speech audio and stream it directly to a file.

    Uses ``with_streaming_response`` for efficient streaming to disk without
    buffering the entire response in memory.

    Args:
        client: An initialized :class:`openai.OpenAI` client.
        text: The text to synthesize (max 4096 characters).
        output_path: Destination file path for the audio.
        model: TTS model — ``"tts-1"`` (fast) or ``"tts-1-hd"`` (quality).
        voice: Voice selection (e.g. ``"alloy"``, ``"echo"``).
        response_format: Audio format (``"mp3"``, ``"wav"``, etc.).
        speed: Playback speed from 0.25 to 4.0.
        instructions: Optional voice style instructions (not supported on tts-1/tts-1-hd).

    Returns:
        The :class:`pathlib.Path` to the written audio file.

    Raises:
        openai.APIError: If the API request fails.
        ValueError: If *text* exceeds 4096 characters.
    """
    if len(text) > 4096:
        raise ValueError(f"Input text length {len(text)} exceeds the 4096-character limit")

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    logger.info("Streaming speech to %s: model=%s, voice=%s", output_path, model, voice)

    kwargs: dict = {
        "model": model,
        "voice": voice,
        "input": text,
        "response_format": response_format,
        "speed": speed,
    }
    if instructions is not None:
        kwargs["instructions"] = instructions

    with client.audio.speech.with_streaming_response.create(**kwargs) as response:
        response.stream_to_file(output_path)

    logger.info("Audio saved to %s", output_path)
    return output_path
