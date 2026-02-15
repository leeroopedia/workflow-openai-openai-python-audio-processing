"""Unit tests for the transcription module."""

from __future__ import annotations

import pytest

from src.audio_processing.transcription import SUPPORTED_AUDIO_FORMATS


def test_supported_formats_not_empty() -> None:
    assert len(SUPPORTED_AUDIO_FORMATS) > 0


def test_common_formats_present() -> None:
    for fmt in ["mp3", "wav", "flac", "ogg"]:
        assert fmt in SUPPORTED_AUDIO_FORMATS


def test_transcribe_audio_rejects_missing_file() -> None:
    """transcribe_audio should raise FileNotFoundError for nonexistent files."""
    from unittest.mock import MagicMock
    from src.audio_processing.transcription import transcribe_audio

    mock_client = MagicMock()

    with pytest.raises(FileNotFoundError):
        transcribe_audio(mock_client, "/nonexistent/file.mp3")


def test_transcribe_audio_verbose_rejects_missing_file() -> None:
    """transcribe_audio_verbose should raise FileNotFoundError for nonexistent files."""
    from unittest.mock import MagicMock
    from src.audio_processing.transcription import transcribe_audio_verbose

    mock_client = MagicMock()

    with pytest.raises(FileNotFoundError):
        transcribe_audio_verbose(mock_client, "/nonexistent/file.mp3")
