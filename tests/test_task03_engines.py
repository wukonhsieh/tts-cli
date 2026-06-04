"""Harness for Task 3 — Engine abstraction layer + F5-TTS adapter (AC-1, AC-3~AC-7)."""
import io
import sys
from unittest.mock import MagicMock, patch

import pytest

from tts_cli.engines import get_engine
from tts_cli.engines.base import BaseEngine
from tts_cli.engines.f5tts import F5TTSEngine


# AC-5: BaseEngine cannot be instantiated directly
def test_base_engine_is_abstract():
    with pytest.raises(TypeError):
        BaseEngine()


# AC-6: get_engine("f5tts") returns F5TTSEngine instance
def test_get_engine_f5tts_returns_correct_type():
    engine = get_engine("f5tts")
    assert isinstance(engine, F5TTSEngine)
    assert isinstance(engine, BaseEngine)


# AC-7 (updated post-Task4): get_engine("indextts2") now returns real engine (not placeholder)
# Behavior when indextts not installed: SystemExit(1) with install hint
def test_get_engine_indextts2_placeholder():
    engine = get_engine("indextts2")
    # Post-Task4: real IndexTTS2Engine replaces placeholder; exits with SystemExit when not installed
    with pytest.raises((NotImplementedError, SystemExit)):
        engine.synthesize("hello", "/dev/null", None, "/tmp/out.wav")


# AC-1: f5-tts not installed → stderr install hint, SystemExit(1)
def test_f5tts_missing_install_gives_clear_error():
    engine = F5TTSEngine()
    fake_stderr = io.StringIO()

    # Remove f5_tts from sys.modules if present, then block the import
    with patch.dict(sys.modules, {"f5_tts": None, "f5_tts.api": None}):
        with patch("sys.stderr", fake_stderr):
            with pytest.raises(SystemExit) as exc_info:
                engine.synthesize("hello", "/dev/null", None, "/tmp/out.wav")

    assert exc_info.value.code == 1
    output = fake_stderr.getvalue()
    assert "f5-tts" in output or "pip install" in output


# AC-3: emo_prompt provided → emo_prompt used as reference audio
def test_f5tts_uses_emo_prompt_when_provided():
    engine = F5TTSEngine()
    mock_f5tts_instance = MagicMock()
    mock_f5tts_class = MagicMock(return_value=mock_f5tts_instance)
    mock_api_module = MagicMock()
    mock_api_module.F5TTS = mock_f5tts_class

    fake_f5_tts = MagicMock()
    fake_f5_tts.api = mock_api_module

    with patch.dict(sys.modules, {"f5_tts": fake_f5_tts, "f5_tts.api": mock_api_module}):
        engine.synthesize(
            text="hello",
            voice_sample="/path/to/voice.wav",
            emo_prompt="/path/to/emotion.wav",
            output_path="/tmp/out.wav",
        )

    mock_f5tts_instance.infer.assert_called_once()
    call_kwargs = mock_f5tts_instance.infer.call_args
    ref_file = call_kwargs.kwargs.get("ref_file") or call_kwargs.args[0]
    assert ref_file == "/path/to/emotion.wav", f"expected emo_prompt as ref_file, got: {ref_file}"


# AC-4: no emo_prompt → voice_sample used as reference audio
def test_f5tts_uses_voice_sample_when_no_emo_prompt():
    engine = F5TTSEngine()
    mock_f5tts_instance = MagicMock()
    mock_f5tts_class = MagicMock(return_value=mock_f5tts_instance)
    mock_api_module = MagicMock()
    mock_api_module.F5TTS = mock_f5tts_class

    fake_f5_tts = MagicMock()
    fake_f5_tts.api = mock_api_module

    with patch.dict(sys.modules, {"f5_tts": fake_f5_tts, "f5_tts.api": mock_api_module}):
        engine.synthesize(
            text="hello",
            voice_sample="/path/to/voice.wav",
            emo_prompt=None,
            output_path="/tmp/out.wav",
        )

    mock_f5tts_instance.infer.assert_called_once()
    call_kwargs = mock_f5tts_instance.infer.call_args
    ref_file = call_kwargs.kwargs.get("ref_file") or call_kwargs.args[0]
    assert ref_file == "/path/to/voice.wav", f"expected voice_sample as ref_file, got: {ref_file}"
