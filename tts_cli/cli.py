import argparse
import sys
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="tts-cli",
        description="Text-to-speech CLI with voice cloning (F5-TTS / IndexTTS2 / CosyVoice2).",
    )
    text_group = p.add_argument_group("text input (choose one)")
    text_group.add_argument("--text", metavar="TEXT", help="Text to synthesize")
    text_group.add_argument("--text-file", metavar="PATH", help="File containing text to synthesize")

    p.add_argument("--voice-sample", required=True, metavar="PATH",
                   help="Reference audio file for voice cloning")
    p.add_argument("--emo-prompt", metavar="PATH",
                   help="Optional emotion audio prompt file (F5-TTS / IndexTTS2 only)")
    p.add_argument("--instruct", metavar="TEXT",
                   help="Optional natural-language style/emotion instruction (CosyVoice2 only)")
    p.add_argument("--engine", required=True, choices=["indextts2", "f5tts", "cosyvoice2"],
                   help="TTS engine to use")
    p.add_argument("--output", default="output.wav", metavar="PATH",
                   help="Output audio file path (default: output.wav)")
    p.add_argument("--format", dest="fmt", default="wav", choices=["wav", "mp3"],
                   help="Output audio format (default: wav)")
    return p


def resolve_text(args: argparse.Namespace) -> str | None:
    if args.text:
        return args.text
    if args.text_file:
        return Path(args.text_file).read_text(encoding="utf-8")
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return None


def validate(args: argparse.Namespace, text: str | None) -> None:
    errors = []
    if not text or not text.strip():
        errors.append("error: no text provided — use --text, --text-file, or pipe via stdin")
    voice = Path(args.voice_sample)
    if not voice.exists():
        errors.append(f"error: --voice-sample path not found: {args.voice_sample}")
    if args.emo_prompt and not Path(args.emo_prompt).exists():
        errors.append(f"error: --emo-prompt path not found: {args.emo_prompt}")
    if errors:
        for msg in errors:
            print(msg, file=sys.stderr)
        sys.exit(1)
