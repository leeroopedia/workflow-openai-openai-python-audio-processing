# OpenAI Audio Processing

> Text-to-speech generation, speech-to-text transcription, and audio translation using the OpenAI Python SDK.

## Overview

### What is this?

A ready-to-use toolkit for converting text into spoken audio, transcribing recordings into text, and translating non-English speech into English. It wraps the OpenAI Audio API into clean, composable Python modules with CLI entry points.

### Why use this?

Working with audio APIs typically involves boilerplate for client setup, file handling, streaming responses, and output formatting. This project encapsulates those details behind simple function calls so you can focus on your application logic. Each audio capability (TTS, transcription, translation) is a self-contained module that can be used independently or combined into pipelines.

### When to use this?

Use this workflow when you need to:

- Generate voiceovers, narration, or spoken alerts from text
- Transcribe meetings, interviews, podcasts, or any audio to text
- Translate foreign-language audio to English

**Example use cases:**
- Accessibility — add speech output to an application for visually impaired users
- Content creation — generate audio versions of written articles
- Multilingual support — translate customer voice messages to English for support teams
- Prototyping — quickly test different voices and models for a voice-enabled product

---

## Quick Start

### Prerequisites

- Python 3.10+
- An [OpenAI API key](https://platform.openai.com/api-keys)

### Installation

```bash
git clone https://github.com/leeroopedia/workflow-openai-openai-python-audio-processing.git
cd workflow-openai-openai-python-audio-processing
pip install -r requirements.txt
```

Set your API key:

```bash
export OPENAI_API_KEY="sk-..."
```

### Basic Usage

**Generate speech from text:**

```bash
python scripts/text_to_speech.py "Hello, welcome to the demo." --voice alloy --output output/hello.mp3
```

**Transcribe an audio file:**

```bash
python scripts/transcribe.py path/to/audio.mp3
```

**Translate non-English audio to English:**

```bash
python scripts/translate.py path/to/foreign_audio.mp3
```

**Run the full pipeline (TTS → Transcribe → Translate):**

```bash
python scripts/full_pipeline.py "The quick brown fox jumped over the lazy dogs."
```

---

## Project Structure

```
workflow-openai-openai-python-audio-processing/
├── README.md
├── requirements.txt
├── .gitignore
├── config/
│   └── default.yaml              # Default model, voice, and format settings
├── src/
│   ├── __init__.py
│   └── audio_processing/
│       ├── __init__.py            # Public API exports
│       ├── client.py              # OpenAI client factory (sync + async)
│       ├── text_to_speech.py      # TTS: synthesize and stream to file
│       ├── transcription.py       # Speech-to-text transcription
│       ├── translation.py         # Audio translation to English
│       └── playback.py            # Real-time streaming playback helper
├── scripts/
│   ├── text_to_speech.py          # CLI: generate speech audio
│   ├── transcribe.py              # CLI: transcribe audio to text
│   ├── translate.py               # CLI: translate audio to English
│   ├── play_speech.py             # CLI: stream and play speech live
│   └── full_pipeline.py           # CLI: TTS → Transcribe → Translate
└── tests/
    ├── __init__.py
    ├── test_text_to_speech.py
    ├── test_transcription.py
    └── test_translation.py
```

**Why this structure?** This is an API-integration workflow with three distinct capabilities (TTS, transcription, translation). Each capability is a separate module under `src/audio_processing/` so they can be imported independently. The `scripts/` directory provides one CLI entry point per capability, plus a combined pipeline script. Configuration defaults live in `config/` and can be overridden via CLI flags.

---

## Configuration

Default settings are in `config/default.yaml`. Every parameter can be overridden via CLI flags.

### Key Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `--model` | Model to use (`tts-1`, `tts-1-hd`, `whisper-1`, `gpt-4o-transcribe`) | Varies by task |
| `--voice` | TTS voice (`alloy`, `echo`, `nova`, `shimmer`, etc.) | `alloy` |
| `--format` | Audio output format (`mp3`, `wav`, `flac`, `pcm`, etc.) | `mp3` |
| `--speed` | TTS playback speed (0.25–4.0) | `1.0` |
| `--language` | ISO-639-1 language hint for transcription | Auto-detect |
| `--temperature` | Sampling temperature (0.0–1.0) | `0.0` |
| `--verbose` | Return detailed JSON with timestamps (transcription) | `false` |

---

## Detailed Usage

### Text-to-Speech

```bash
# Basic usage — save as MP3
python scripts/text_to_speech.py "Hello world" -o output/hello.mp3

# High-quality model with a different voice
python scripts/text_to_speech.py "Important announcement" -m tts-1-hd -v nova

# WAV format at 1.5x speed
python scripts/text_to_speech.py "Fast speech" -f wav -s 1.5
```

#### Programmatic usage

```python
from src.audio_processing.client import create_client
from src.audio_processing.text_to_speech import stream_speech_to_file

client = create_client()
stream_speech_to_file(client, "Hello!", output_path="hello.mp3", voice="echo")
```

### Transcription

```bash
# Basic transcription
python scripts/transcribe.py recording.mp3

# Specify language for better accuracy
python scripts/transcribe.py recording.mp3 --language en

# Verbose output with timestamps
python scripts/transcribe.py recording.mp3 --verbose
```

#### Programmatic usage

```python
from src.audio_processing.client import create_client
from src.audio_processing.transcription import transcribe_audio

client = create_client()
text = transcribe_audio(client, "recording.mp3", language="en")
print(text)
```

### Translation

```bash
# Translate French audio to English
python scripts/translate.py french_audio.mp3

# Get SRT subtitle output
python scripts/translate.py french_audio.mp3 --format srt
```

### Live Playback

Requires `sounddevice` (`pip install 'openai[voice]'`):

```bash
python scripts/play_speech.py "This will play through your speakers" --voice shimmer
```

---

## Development

### Running Tests

```bash
pip install pytest
pytest tests/ -v
```

### Syntax Verification

```bash
python -m py_compile src/audio_processing/client.py
python -m py_compile src/audio_processing/text_to_speech.py
python -m py_compile src/audio_processing/transcription.py
python -m py_compile src/audio_processing/translation.py
python -m py_compile src/audio_processing/playback.py
```

---

## References

- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [OpenAI Audio API Reference](https://platform.openai.com/docs/api-reference/audio)
- [Text-to-Speech Guide](https://platform.openai.com/docs/guides/text-to-speech)
- [Speech-to-Text Guide](https://platform.openai.com/docs/guides/speech-to-text)

---

## License

MIT
