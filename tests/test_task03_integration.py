"""
Integration test for Task 3 — AC-2 (requires f5-tts installed + model download).
Run with: python -m pytest tests/test_task03_integration.py -v -m integration
"""
import subprocess
import tempfile
from pathlib import Path

import pytest


@pytest.mark.integration
def test_f5tts_synthesizes_wav_file():
    """AC-2: f5-tts installed + valid wav → out.wav created with size > 0."""
    pytest.importorskip("f5_tts", reason="f5-tts not installed")

    samples_dir = Path(__file__).parent.parent / "samples"
    ref_wav = samples_dir / "reference.wav"
    if not ref_wav.exists():
        pytest.skip("samples/reference.wav not found — run Task 6 first")

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        out_path = tmp.name

    result = subprocess.run(
        [
            "tts-cli",
            "--engine", "f5tts",
            "--voice-sample", str(ref_wav),
            "--text", "Hello, this is a test.",
            "--output", out_path,
        ],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, f"CLI failed:\n{result.stderr}"
    assert Path(out_path).exists(), "output WAV not created"
    assert Path(out_path).stat().st_size > 0, "output WAV is empty"
