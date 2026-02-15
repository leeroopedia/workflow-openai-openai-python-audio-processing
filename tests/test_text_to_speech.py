"""Unit tests for the text_to_speech module."""

from __future__ import annotations

import pytest

from src.audio_processing.text_to_speech import AVAILABLE_VOICES, SUPPORTED_FORMATS


def test_available_voices_not_empty() -> None:
    assert len(AVAILABLE_VOICES) > 0


def test_alloy_in_voices() -> None:
    assert "alloy" in AVAILABLE_VOICES


def test_supported_formats_include_mp3() -> None:
    assert "mp3" in SUPPORTED_FORMATS


def test_supported_formats_include_pcm() -> None:
    assert "pcm" in SUPPORTED_FORMATS


def test_synthesize_speech_rejects_long_text() -> None:
    """synthesize_speech should reject text over 4096 characters."""
    from unittest.mock import MagicMock
    from src.audio_processing.text_to_speech import synthesize_speech

    mock_client = MagicMock()
    long_text = "a" * 4097

    with pytest.raises(ValueError, match="4096-character limit"):
        synthesize_speech(mock_client, long_text)


def test_stream_speech_to_file_rejects_long_text() -> None:
    """stream_speech_to_file should reject text over 4096 characters."""
    from unittest.mock import MagicMock
    from src.audio_processing.text_to_speech import stream_speech_to_file

    mock_client = MagicMock()
    long_text = "a" * 4097

    with pytest.raises(ValueError, match="4096-character limit"):
        stream_speech_to_file(mock_client, long_text, "/tmp/test.mp3")
