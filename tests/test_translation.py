"""Unit tests for the translation module."""

from __future__ import annotations

import pytest


def test_translate_audio_rejects_missing_file() -> None:
    """translate_audio should raise FileNotFoundError for nonexistent files."""
    from unittest.mock import MagicMock
    from src.audio_processing.translation import translate_audio

    mock_client = MagicMock()

    with pytest.raises(FileNotFoundError):
        translate_audio(mock_client, "/nonexistent/audio.mp3")
