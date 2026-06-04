# tts-cli

A command-line tool for text-to-speech synthesis with zero-shot voice cloning. Supports [F5-TTS](https://github.com/SWivid/F5-TTS), [IndexTTS2](https://github.com/index-labs/indextts), and [CosyVoice 2.0](https://github.com/FunAudioLLM/CosyVoice) engines.

## Features

- Zero-shot voice cloning from a short audio sample
- Optional emotion audio prompt to control speaking style (F5-TTS / IndexTTS2)
- Natural-language emotion/style instruction via `--instruct` (CosyVoice2)
- Switchable TTS engines (`f5tts` / `indextts2` / `cosyvoice2`)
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

Choose one (or more):

**F5-TTS**
```bash
pip install f5-tts
```

**IndexTTS2**
```bash
pip install git+https://github.com/index-labs/indextts.git
```

**CosyVoice 2.0** (requires git clone — not available on PyPI)
```bash
git clone --recursive https://github.com/FunAudioLLM/CosyVoice.git
cd CosyVoice
conda create -n cosyvoice -y python=3.10
conda activate cosyvoice
pip install -r requirements.txt
```

Download the pretrained model (run once, inside the cosyvoice environment):
```bash
# Option A: ModelScope
python -c "from modelscope import snapshot_download; snapshot_download('iic/CosyVoice2-0.5B', local_dir='pretrained_models/CosyVoice2-0.5B')"

# Option B: HuggingFace
python -c "from huggingface_hub import snapshot_download; snapshot_download('FunAudioLLM/CosyVoice2-0.5B', local_dir='pretrained_models/CosyVoice2-0.5B')"
```

Add CosyVoice to your Python path and (optionally) set the model directory:
```bash
export PYTHONPATH=/path/to/CosyVoice:$PYTHONPATH
export COSYVOICE_MODEL_DIR=/path/to/pretrained_models/CosyVoice2-0.5B  # optional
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

# With emotion audio prompt (F5-TTS / IndexTTS2)
tts-cli --engine f5tts --voice-sample my_voice.wav --emo-prompt emotion.wav \
        --text "This sounds excited!" --output excited.wav

# CosyVoice2 — basic voice cloning
tts-cli --engine cosyvoice2 --voice-sample my_voice.wav --text "Hello!" --output hello_cv2.wav

# CosyVoice2 — instruction-guided emotion
tts-cli --engine cosyvoice2 --voice-sample my_voice.wav \
        --instruct "用輕鬆愉快的語氣說" --text "今天天氣真好！" --output happy.wav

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
| `--emo-prompt PATH` | path | no | — | Emotion audio prompt — F5-TTS / IndexTTS2 only |
| `--instruct TEXT` | string | no | — | Natural-language style/emotion instruction — CosyVoice2 only |
| `--engine {f5tts,indextts2,cosyvoice2}` | choice | **yes** | — | TTS engine to use |
| `--output PATH` | path | no | `output.wav` | Output audio file path |
| `--format {wav,mp3}` | choice | no | `wav` | Output format |

¹ At least one text source is required (`--text`, `--text-file`, or stdin). Priority: `--text` > `--text-file` > stdin.

> **Cross-parameter notes**:
> - `--emo-prompt` is ignored (with a warning) when `--engine cosyvoice2` is used
> - `--instruct` is ignored (with a warning) when `--engine f5tts` or `--engine indextts2` is used

---

## Engine Comparison

| Feature | F5-TTS | IndexTTS2 | CosyVoice 2.0 |
|---|---|---|---|
| Voice cloning | ✅ Zero-shot | ✅ Zero-shot | ✅ Zero-shot |
| Emotion control | ✅ Audio prompt | ✅ Audio prompt | ✅ Text instruction (`--instruct`) |
| Emotion method | `emo_prompt` replaces reference audio | Separate `emo_prompt` parameter | Natural-language `instruct_text` |
| Language support | Multilingual | Multilingual | ZH / EN / JA / KO + mixed |
| Install source | PyPI (`pip install f5-tts`) | GitHub (pip install from repo) | GitHub clone + conda env |
| Model size | ~1GB | ~1GB | ~1GB (CosyVoice2-0.5B) |
| GPU recommended | Yes | Yes | Yes |

**F5-TTS**: uses `emo_prompt` as the sole reference audio (style + voice combined). When both `--voice-sample` and `--emo-prompt` are provided, `emo_prompt` takes priority.

**IndexTTS2**: natively separates voice identity (`--voice-sample`) from emotion style (`--emo-prompt`).

**CosyVoice 2.0**: uses natural-language instructions for style control (`--instruct`). Supports `inference_zero_shot` (voice cloning only) and `inference_instruct2` (voice + instruction). The `--emo-prompt` audio parameter is not applicable.

---

## Samples

The `samples/` directory contains runnable demo scripts and a reference audio file.

> **Note**: `samples/reference.wav` is a 440Hz sine wave (not real speech). Replace it with a real voice recording (3–10 seconds) to see actual voice cloning results.

### Run the demos

```bash
# F5-TTS basic synthesis
bash samples/run_f5tts.sh

# IndexTTS2 basic synthesis
bash samples/run_indextts2.sh

# Emotion audio prompt demo
bash samples/run_with_emotion.sh
bash samples/run_with_emotion.sh indextts2

# CosyVoice2 zero-shot synthesis
bash samples/run_cosyvoice2.sh

# CosyVoice2 instruct-mode synthesis (default instruction; pass custom as arg)
bash samples/run_cosyvoice2_instruct.sh
bash samples/run_cosyvoice2_instruct.sh "speak slowly and clearly"
```

### Regenerate reference.wav

```bash
python samples/generate_sample_wav.py
```

---

## Tips & Known Limitations

- **Voice sample quality**: For best cloning results, use a clean 3–10 second mono WAV recording.
- **First run**: Engines download model weights on first use (several GB). Ensure sufficient disk space and a stable internet connection.
- **GPU**: All engines run on CPU but are significantly faster on CUDA or Apple Silicon (MPS) GPUs.
- **CosyVoice2 PYTHONPATH**: The `cosyvoice` module must be importable. Set `PYTHONPATH` to the CosyVoice repo root before running tts-cli.
- **CosyVoice2 model dir**: Default is `pretrained_models/CosyVoice2-0.5B` (relative to working directory). Override with `COSYVOICE_MODEL_DIR=/absolute/path`.
- **IndexTTS2 API**: The `indextts` package API may evolve; check the [official repo](https://github.com/index-labs/indextts) if synthesis fails after an update.
- **F5-TTS ref_text**: This tool passes `ref_text=""` to trigger automatic transcription. Requires whisper in the F5-TTS installation.
