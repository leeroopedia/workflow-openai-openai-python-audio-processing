"""
Speech-to-text transcription using the OpenAI Audio API.

Supports basic text output, verbose JSON with timestamps, and streaming
transcription for long audio files.
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional, Union

from openai import OpenAI

logger = logging.getLogger(__name__)

# Audio formats accepted by the transcription endpoint
SUPPORTED_AUDIO_FORMATS = [
    "flac", "mp3", "mp4", "mpeg", "mpga", "m4a", "ogg", "wav", "webm",
]


def transcribe_audio(
    client: OpenAI,
    audio_file: Union[str, Path],
    *,
    model: str = "whisper-1",
    language: Optional[str] = None,
    prompt: Optional[str] = None,
    temperature: float = 0.0,
) -> str:
    """Transcribe an audio file to plain text.

    Args:
        client: An initialized :class:`openai.OpenAI` client.
        audio_file: Path to the audio file to transcribe.
        model: Transcription model (``"whisper-1"``, ``"gpt-4o-transcribe"``, etc.).
        language: ISO-639-1 language code to guide transcription (e.g. ``"en"``).
        prompt: Optional text to guide the model's style.
        temperature: Sampling temperature between 0 and 1.

    Returns:
        The transcribed text as a string.

    Raises:
        FileNotFoundError: If *audio_file* does not exist.
        openai.APIError: If the API request fails.
    """
    audio_path = Path(audio_file)
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    logger.info("Transcribing %s with model=%s", audio_path.name, model)

    kwargs: dict = {
        "model": model,
        "file": audio_path,
        "response_format": "text",
        "temperature": temperature,
    }
    if language is not None:
        kwargs["language"] = language
    if prompt is not None:
        kwargs["prompt"] = prompt

    result = client.audio.transcriptions.create(**kwargs)

    # When response_format="text", the result is a plain string
    text = result if isinstance(result, str) else result.text
    logger.info("Transcription complete (%d characters)", len(text))
    return text


def transcribe_audio_verbose(
    client: OpenAI,
    audio_file: Union[str, Path],
    *,
    model: str = "whisper-1",
    language: Optional[str] = None,
    prompt: Optional[str] = None,
    temperature: float = 0.0,
    timestamp_granularities: Optional[list[str]] = None,
) -> dict:
    """Transcribe an audio file with detailed metadata.

    Returns verbose JSON including timestamps, detected language, and duration.

    Args:
        client: An initialized :class:`openai.OpenAI` client.
        audio_file: Path to the audio file to transcribe.
        model: Transcription model.
        language: ISO-639-1 language code.
        prompt: Optional text to guide the model's style.
        temperature: Sampling temperature between 0 and 1.
        timestamp_granularities: List of ``"word"`` and/or ``"segment"``
            for fine-grained timestamps.

    Returns:
        A dictionary with keys ``text``, ``language``, ``duration``, and
        ``segments`` (or ``words`` if requested).

    Raises:
        FileNotFoundError: If *audio_file* does not exist.
        openai.APIError: If the API request fails.
    """
    audio_path = Path(audio_file)
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    logger.info("Transcribing (verbose) %s with model=%s", audio_path.name, model)

    kwargs: dict = {
        "model": model,
        "file": audio_path,
        "response_format": "verbose_json",
        "temperature": temperature,
    }
    if language is not None:
        kwargs["language"] = language
    if prompt is not None:
        kwargs["prompt"] = prompt
    if timestamp_granularities is not None:
        kwargs["timestamp_granularities"] = timestamp_granularities

    result = client.audio.transcriptions.create(**kwargs)

    verbose = result.model_dump() if hasattr(result, "model_dump") else dict(result)
    logger.info("Verbose transcription complete: language=%s", verbose.get("language"))
    return verbose
