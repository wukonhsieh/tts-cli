"""Harness for Task 4 — IndexTTS2 adapter (AC-1, AC-3~AC-6)."""
import io
import sys
from unittest.mock import MagicMock, patch

import pytest

from tts_cli.engines import get_engine
from tts_cli.engines.base import BaseEngine
from tts_cli.engines.indextts2 import IndexTTS2Engine


# AC-5: get_engine("indextts2") returns IndexTTS2Engine (not the old placeholder)
def test_get_engine_indextts2_returns_correct_type():
    engine = get_engine("indextts2")
    assert isinstance(engine, IndexTTS2Engine)
    assert isinstance(engine, BaseEngine)


# AC-6 / AC-1 (unit): indextts not installed → SystemExit(1) with install hint
def test_indextts2_missing_install_gives_clear_error():
    engine = IndexTTS2Engine()
    fake_stderr = io.StringIO()

    with patch.dict(sys.modules, {"indextts": None, "indextts.infer": None}):
        with patch("sys.stderr", fake_stderr):
            with pytest.raises(SystemExit) as exc_info:
                engine.synthesize("hello", "/dev/null", None, "/tmp/out.wav")

    assert exc_info.value.code == 1
    output = fake_stderr.getvalue()
    assert "indextts" in output or "pip install" in output


# AC-3: emo_prompt=None → None passed to IndexTTS API
def test_indextts2_passes_none_emo_prompt():
    engine = IndexTTS2Engine()
    mock_model = MagicMock()
    mock_index_tts_class = MagicMock(return_value=mock_model)
    mock_infer_module = MagicMock()
    mock_infer_module.IndexTTS = mock_index_tts_class
    mock_indextts = MagicMock()
    mock_indextts.infer = mock_infer_module

    with patch.dict(sys.modules, {"indextts": mock_indextts, "indextts.infer": mock_infer_module}):
        engine.synthesize(
            text="hello",
            voice_sample="/path/voice.wav",
            emo_prompt=None,
            output_path="/tmp/out.wav",
        )

    mock_model.infer.assert_called_once()
    call_kwargs = mock_model.infer.call_args.kwargs
    assert call_kwargs.get("emo_prompt") is None


# AC-4: emo_prompt provided → passed to IndexTTS API
def test_indextts2_passes_emo_prompt_when_provided():
    engine = IndexTTS2Engine()
    mock_model = MagicMock()
    mock_index_tts_class = MagicMock(return_value=mock_model)
    mock_infer_module = MagicMock()
    mock_infer_module.IndexTTS = mock_index_tts_class
    mock_indextts = MagicMock()
    mock_indextts.infer = mock_infer_module

    with patch.dict(sys.modules, {"indextts": mock_indextts, "indextts.infer": mock_infer_module}):
        engine.synthesize(
            text="hello",
            voice_sample="/path/voice.wav",
            emo_prompt="/path/emotion.wav",
            output_path="/tmp/out.wav",
        )

    mock_model.infer.assert_called_once()
    call_kwargs = mock_model.infer.call_args.kwargs
    assert call_kwargs.get("emo_prompt") == "/path/emotion.wav"


# AC-1 (subprocess): indextts not installed → CLI exits 1 with stderr hint
def test_indextts2_cli_install_hint(tmp_path):
    import subprocess
    result = subprocess.run(
        ["tts-cli", "--engine", "indextts2", "--voice-sample", "/dev/null", "--text", "hi"],
        capture_output=True, text=True,
    )
    assert result.returncode == 1
    assert "indextts" in result.stderr or "pip install" in result.stderr
