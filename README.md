# tts-cli

A command-line tool for text-to-speech synthesis with zero-shot voice cloning. Supports [F5-TTS](https://github.com/SWivid/F5-TTS) and [IndexTTS2](https://github.com/index-labs/indextts) engines.

## Features

- Zero-shot voice cloning from a short audio sample
- Optional emotion audio prompt to control speaking style
- Switchable TTS engines (`f5tts` / `indextts2`)
- WAV output (MP3 optional via pydub + ffmpeg)
- Text input via argument, file, or stdin pipe

---

## Installation

### 1. Install tts-cli

```bash
git clone https://github.com/your-org/tts-cli.git
cd tts-cli
pip install -e .
```

### 2. Install a TTS engine

Choose one (or both):

**F5-TTS**
```bash
pip install f5-tts
```

**IndexTTS2**
```bash
pip install git+https://github.com/index-labs/indextts.git
```

### 3. (Optional) MP3 output support

```bash
pip install pydub
# Also install ffmpeg on your system:
# macOS:  brew install ffmpeg
# Ubuntu: sudo apt install ffmpeg
```

---

## Quick Start

```bash
# Basic synthesis with F5-TTS
tts-cli --engine f5tts --voice-sample my_voice.wav --text "Hello, world!" --output hello.wav

# With emotion prompt
tts-cli --engine f5tts --voice-sample my_voice.wav --emo-prompt emotion.wav \
        --text "This sounds excited!" --output excited.wav

# From a text file
tts-cli --engine indextts2 --voice-sample my_voice.wav --text-file script.txt --output speech.wav

# Pipe text via stdin
echo "Synthesize this." | tts-cli --engine f5tts --voice-sample my_voice.wav --output out.wav

# MP3 output
tts-cli --engine f5tts --voice-sample my_voice.wav --text "Hi" --output out.mp3 --format mp3
```

---

## CLI Reference

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `--text TEXT` | string | no¹ | — | Text to synthesize |
| `--text-file PATH` | path | no¹ | — | File containing text to synthesize |
| (stdin) | pipe | no¹ | — | Text piped via stdin |
| `--voice-sample PATH` | path | **yes** | — | Reference audio for voice cloning (WAV, 3–10s recommended) |
| `--emo-prompt PATH` | path | no | — | Emotion audio prompt (controls speaking style) |
| `--engine {f5tts,indextts2}` | choice | **yes** | — | TTS engine to use |
| `--output PATH` | path | no | `output.wav` | Output audio file path |
| `--format {wav,mp3}` | choice | no | `wav` | Output format |

¹ At least one text source is required (`--text`, `--text-file`, or stdin). Priority: `--text` > `--text-file` > stdin.

---

## Engine Comparison

| Feature | F5-TTS | IndexTTS2 |
|---|---|---|
| Voice cloning | ✅ Zero-shot | ✅ Zero-shot |
| Emotion prompt | ✅ (as reference audio) | ✅ (native support) |
| `emo_prompt` handling | `emo_prompt` replaces reference audio | Passed as separate emotion parameter |
| Language support | Multilingual | Multilingual |
| Install source | PyPI (`pip install f5-tts`) | GitHub (pip install from repo) |
| GPU recommended | Yes | Yes |

**F5-TTS** uses the emotion prompt as the single reference audio (style + voice combined). When both `--voice-sample` and `--emo-prompt` are provided, `emo_prompt` takes priority as the reference.

**IndexTTS2** natively separates voice identity (`--voice-sample`) from emotion style (`--emo-prompt`), enabling finer control.

---

## Samples

The `samples/` directory contains runnable demo scripts and a reference audio file.

> **Note**: `samples/reference.wav` is a 440Hz sine wave (not real speech). Replace it with a real voice recording (3–10 seconds) to hear actual voice cloning results.

### Run the demos

```bash
# F5-TTS basic synthesis
bash samples/run_f5tts.sh

# IndexTTS2 basic synthesis
bash samples/run_indextts2.sh

# Emotion prompt demo (defaults to F5-TTS; pass "indextts2" to switch)
bash samples/run_with_emotion.sh
bash samples/run_with_emotion.sh indextts2
```

### Regenerate reference.wav

```bash
python samples/generate_sample_wav.py
```

---

## Tips & Known Limitations

- **Voice sample quality**: For best cloning results, use a clean 3–10 second mono WAV recording. Longer samples may slow inference without improving quality.
- **First run**: Both engines download model weights on first use (several GB). Ensure sufficient disk space and a stable internet connection.
- **GPU**: Both engines run on CPU but are significantly faster on CUDA or Apple Silicon (MPS) GPUs.
- **IndexTTS2 API**: The `indextts` package API may evolve; check the [official repo](https://github.com/index-labs/indextts) if synthesis fails after an update.
- **F5-TTS ref_text**: This tool uses `ref_text=""` to trigger automatic transcription of the reference audio. This requires whisper to be available in the F5-TTS installation.
