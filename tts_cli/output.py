import os
import sys
import tempfile
from pathlib import Path


def maybe_convert(wav_path: str, output_path: str, fmt: str) -> None:
    """Convert wav_path to output_path in fmt. For 'wav', moves/renames in-place."""
    if fmt == "wav":
        if wav_path != output_path:
            os.replace(wav_path, output_path)
        return

    # mp3 conversion
    try:
        from pydub import AudioSegment
    except ImportError:
        print(
            "error: pydub is not installed — required for --format mp3.\n"
            "Install it with: pip install pydub\n"
            "Also ensure ffmpeg is available on your PATH.",
            file=sys.stderr,
        )
        sys.exit(1)

    audio = AudioSegment.from_wav(wav_path)
    audio.export(output_path, format="mp3")
    if wav_path != output_path:
        Path(wav_path).unlink(missing_ok=True)
