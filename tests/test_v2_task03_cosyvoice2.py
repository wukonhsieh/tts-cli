"""Harness for v2 Task 3 — CosyVoice2Engine + factory."""
import io
import sys
from unittest.mock import MagicMock, patch, call

import pytest

from tts_cli.engines import get_engine
from tts_cli.engines.base import BaseEngine
from tts_cli.engines.cosyvoice2 import CosyVoice2Engine


# AC-4: get_engine("cosyvoice2") returns CosyVoice2Engine
def test_get_engine_cosyvoice2_returns_correct_type():
    engine = get_engine("cosyvoice2")
    assert isinstance(engine, CosyVoice2Engine)
    assert isinstance(engine, BaseEngine)


# AC-1: cosyvoice not installed → SystemExit(1) with install hint
def test_cosyvoice2_missing_gives_install_hint():
    engine = CosyVoice2Engine()
    fake_stderr = io.StringIO()

    # Block cosyvoice import; torchaudio must succeed (or be mocked too)
    mock_torchaudio = _make_mock_torchaudio()

    with patch.dict(sys.modules, {
        "cosyvoice": None,
        "cosyvoice.cli": None,
        "cosyvoice.cli.cosyvoice": None,
        "torchaudio": mock_torchaudio,
    }):
        with patch("sys.stderr", fake_stderr):
            with pytest.raises(SystemExit) as exc:
                engine.synthesize("hello", "/dev/null", None, "/tmp/out.wav")

    assert exc.value.code == 1
    output = fake_stderr.getvalue()
    assert "cosyvoice" in output.lower() or "clone" in output.lower()


# AC-2: instruct=None → inference_zero_shot called
def test_cosyvoice2_zero_shot_when_no_instruct():
    engine = CosyVoice2Engine()
    mock_model, mock_cv2_class, mock_torchaudio = _setup_mocks()

    with _patch_deps(mock_cv2_class, mock_torchaudio):
        engine.synthesize("hello", "/fake/voice.wav", None, "/tmp/out.wav")

    mock_model.inference_zero_shot.assert_called_once()
    mock_model.inference_instruct2.assert_not_called()
    # prompt_text should be empty string
    call_args = mock_model.inference_zero_shot.call_args
    assert call_args.args[0] == "hello"
    assert call_args.args[1] == ""


# AC-3: instruct="speak happily" → inference_instruct2 called with correct instruct
def test_cosyvoice2_instruct2_when_instruct_provided():
    engine = CosyVoice2Engine()
    mock_model, mock_cv2_class, mock_torchaudio = _setup_mocks()

    with _patch_deps(mock_cv2_class, mock_torchaudio):
        engine.synthesize("hello", "/fake/voice.wav", None, "/tmp/out.wav",
                          instruct="speak happily")

    mock_model.inference_zero_shot.assert_not_called()
    mock_model.inference_instruct2.assert_called_once()
    call_args = mock_model.inference_instruct2.call_args
    assert call_args.args[0] == "hello"
    assert call_args.args[1] == "speak happily"


# AC-5: torchaudio.save called with output_path
def test_cosyvoice2_saves_to_output_path():
    engine = CosyVoice2Engine()
    mock_model, mock_cv2_class, mock_torchaudio = _setup_mocks()

    with _patch_deps(mock_cv2_class, mock_torchaudio):
        engine.synthesize("hello", "/fake/voice.wav", None, "/tmp/specific_out.wav")

    mock_torchaudio.save.assert_called_once()
    save_args = mock_torchaudio.save.call_args
    assert save_args.args[0] == "/tmp/specific_out.wav"


# --- helpers ---

def _make_mock_torchaudio():
    import torch
    mock_ta = MagicMock()
    mock_ta.load.return_value = (torch.zeros(1, 22050), 22050)
    mock_ta.transforms.Resample.return_value = MagicMock(
        side_effect=lambda x: x
    )
    return mock_ta


def _setup_mocks():
    import torch
    mock_model = MagicMock()
    mock_model.sample_rate = 22050
    dummy_chunk = {"tts_speech": torch.zeros(1, 1000)}
    mock_model.inference_zero_shot.return_value = iter([dummy_chunk])
    mock_model.inference_instruct2.return_value = iter([dummy_chunk])

    mock_cv2_class = MagicMock(return_value=mock_model)
    mock_torchaudio = _make_mock_torchaudio()
    return mock_model, mock_cv2_class, mock_torchaudio


from contextlib import contextmanager

@contextmanager
def _patch_deps(mock_cv2_class, mock_torchaudio):
    mock_cosyvoice_module = MagicMock()
    mock_cosyvoice_cli = MagicMock()
    mock_cosyvoice_cli_cosyvoice = MagicMock()
    mock_cosyvoice_cli_cosyvoice.CosyVoice2 = mock_cv2_class

    with patch.dict(sys.modules, {
        "torchaudio": mock_torchaudio,
        "cosyvoice": mock_cosyvoice_module,
        "cosyvoice.cli": mock_cosyvoice_cli,
        "cosyvoice.cli.cosyvoice": mock_cosyvoice_cli_cosyvoice,
        "torch": __import__("torch"),
    }):
        yield
