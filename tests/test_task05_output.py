"""Harness for Task 5 — output handling + progress messages."""
import io
import sys
import tempfile
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from tts_cli.output import maybe_convert


# AC-2: --format wav → no conversion, file moved if paths differ
def test_maybe_convert_wav_is_noop_same_path(tmp_path):
    wav = tmp_path / "out.wav"
    wav.write_bytes(b"RIFF")
    maybe_convert(str(wav), str(wav), "wav")
    assert wav.exists()


def test_maybe_convert_wav_moves_when_paths_differ(tmp_path):
    src = tmp_path / "tmp.wav"
    dst = tmp_path / "out.wav"
    src.write_bytes(b"RIFF")
    maybe_convert(str(src), str(dst), "wav")
    assert dst.exists()
    assert not src.exists()


# AC-3: --format mp3, pydub not installed → SystemExit(1) with pydub hint
def test_maybe_convert_mp3_missing_pydub():
    fake_stderr = io.StringIO()
    with patch.dict(sys.modules, {"pydub": None}):
        with patch("sys.stderr", fake_stderr):
            with pytest.raises(SystemExit) as exc_info:
                maybe_convert("/tmp/in.wav", "/tmp/out.mp3", "mp3")
    assert exc_info.value.code == 1
    assert "pydub" in fake_stderr.getvalue()


# AC-4: --format mp3, pydub installed → AudioSegment.from_wav + export called
def test_maybe_convert_mp3_with_pydub(tmp_path):
    src = tmp_path / "in.wav"
    src.write_bytes(b"RIFF")
    dst = tmp_path / "out.mp3"

    mock_audio = MagicMock()
    mock_segment = MagicMock()
    mock_segment.from_wav = MagicMock(return_value=mock_audio)

    mock_pydub = MagicMock()
    mock_pydub.AudioSegment = mock_segment

    with patch.dict(sys.modules, {"pydub": mock_pydub}):
        maybe_convert(str(src), str(dst), "mp3")

    mock_segment.from_wav.assert_called_once_with(str(src))
    mock_audio.export.assert_called_once_with(str(dst), format="mp3")


# AC-1: progress messages appear on stderr during synthesis (mock engine)
def test_progress_messages_on_stderr():
    import subprocess
    # Use a mock that injects a fake engine — instead, test via CLI with missing engine install
    # Verify stderr contains progress markers when validation passes but engine fails gracefully
    result = subprocess.run(
        ["tts-cli", "--engine", "f5tts", "--voice-sample", "/dev/null", "--text", "hi"],
        capture_output=True, text=True,
    )
    # Progress start message should appear before engine error
    assert "[tts-cli] engine=f5tts" in result.stderr
    assert "text_len=2" in result.stderr
