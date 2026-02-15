"""
Audio translation using the OpenAI Audio API.

Translates non-English audio to English text using the Whisper model.
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional, Union

from openai import OpenAI

logger = logging.getLogger(__name__)


def translate_audio(
    client: OpenAI,
    audio_file: Union[str, Path],
    *,
    model: str = "whisper-1",
    prompt: Optional[str] = None,
    temperature: float = 0.0,
    response_format: str = "json",
) -> str:
    """Translate non-English audio to English text.

    Args:
        client: An initialized :class:`openai.OpenAI` client.
        audio_file: Path to the audio file to translate.
        model: Translation model (currently only ``"whisper-1"``).
        prompt: Optional text to guide the model's style or provide context.
        temperature: Sampling temperature between 0 and 1.
        response_format: Output format — ``"json"``, ``"text"``, ``"srt"``,
            ``"verbose_json"``, or ``"vtt"``.

    Returns:
        The translated English text as a string.

    Raises:
        FileNotFoundError: If *audio_file* does not exist.
        openai.APIError: If the API request fails.
    """
    audio_path = Path(audio_file)
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    logger.info("Translating %s to English with model=%s", audio_path.name, model)

    kwargs: dict = {
        "model": model,
        "file": audio_path,
        "response_format": response_format,
        "temperature": temperature,
    }
    if prompt is not None:
        kwargs["prompt"] = prompt

    result = client.audio.translations.create(**kwargs)

    # Result type depends on response_format
    if isinstance(result, str):
        text = result
    else:
        text = result.text

    logger.info("Translation complete (%d characters)", len(text))
    return text
