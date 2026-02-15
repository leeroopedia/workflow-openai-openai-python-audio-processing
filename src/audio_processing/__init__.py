"""OpenAI Audio Processing — TTS, transcription, and translation utilities."""

from src.audio_processing.client import create_client, create_async_client
from src.audio_processing.text_to_speech import synthesize_speech, stream_speech_to_file
from src.audio_processing.transcription import transcribe_audio, transcribe_audio_verbose
from src.audio_processing.translation import translate_audio

__all__ = [
    "create_client",
    "create_async_client",
    "synthesize_speech",
    "stream_speech_to_file",
    "transcribe_audio",
    "transcribe_audio_verbose",
    "translate_audio",
]
