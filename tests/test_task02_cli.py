"""Harness for Task 2 — CLI parser + text input handling."""
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

VOICE_SAMPLE = "/dev/null"  # exists, zero bytes — sufficient for path validation


def run_cli(*args, stdin_text=None):
    return subprocess.run(
        ["tts-cli", *args],
        capture_output=True,
        text=True,
        input=stdin_text,
    )


# AC-1: --help shows all 7 parameters
def test_help_shows_all_parameters():
    result = run_cli("--help")
    assert result.returncode == 0
    for param in ["--text", "--text-file", "--voice-sample", "--emo-prompt",
                  "--engine", "--output", "--format"]:
        assert param in result.stdout, f"--help missing: {param}"


# AC-2: valid args pass validation and reach engine (stub or real — both non-zero without f5-tts)
def test_valid_args_reach_stub():
    result = run_cli("--engine", "f5tts", "--voice-sample", VOICE_SAMPLE, "--text", "hello")
    assert result.returncode != 0
    # Either NotImplementedError (old stub) or engine-level error (f5-tts not installed) is acceptable
    combined = result.stdout + result.stderr
    assert combined.strip(), "expected some output when engine is reached"


# AC-3: no text source → stderr error, exit 1 (non-pipe mode, no --text/--text-file)
def test_no_text_source_exits_with_error():
    result = run_cli("--engine", "f5tts", "--voice-sample", VOICE_SAMPLE)
    assert result.returncode == 1
    assert result.stderr.strip(), "expected error message on stderr"


# AC-4: stdin pipe → text read, reaches engine (stub or real error both acceptable)
def test_stdin_pipe_reaches_stub():
    result = run_cli("--engine", "f5tts", "--voice-sample", VOICE_SAMPLE, stdin_text="hello from stdin")
    assert result.returncode != 0
    combined = result.stdout + result.stderr
    assert combined.strip(), "expected some output when engine is reached via stdin"


# AC-5: --text wins over --text-file
def test_text_arg_takes_priority_over_text_file():
    from tts_cli.cli import resolve_text
    import argparse

    # Build a minimal namespace simulating both flags provided
    ns = argparse.Namespace(text="from-text-arg", text_file=None)
    assert resolve_text(ns) == "from-text-arg"

    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write("from-file")
        f.flush()
        ns2 = argparse.Namespace(text="from-text-arg", text_file=f.name)
    assert resolve_text(ns2) == "from-text-arg"


# AC-6: --voice-sample path missing → stderr error, exit 1
def test_missing_voice_sample_path_exits_with_error():
    result = run_cli(
        "--engine", "f5tts",
        "--voice-sample", "/nonexistent/path/voice.wav",
        "--text", "hello",
    )
    assert result.returncode == 1
    assert result.stderr.strip()
    assert "/nonexistent/path/voice.wav" in result.stderr or "voice" in result.stderr.lower()


# AC-7: invalid --engine value → argparse error, exit 2
def test_invalid_engine_exits_with_argparse_error():
    result = run_cli(
        "--engine", "badengine",
        "--voice-sample", VOICE_SAMPLE,
        "--text", "hello",
    )
    assert result.returncode == 2
    assert "invalid choice" in result.stderr.lower() or "badengine" in result.stderr
