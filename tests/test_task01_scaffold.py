"""Harness for Task 1 — Package Scaffolding acceptance criteria."""
import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent


def test_required_files_exist():
    required = [
        "tts_cli/__init__.py",
        "tts_cli/__main__.py",
        "pyproject.toml",
        "requirements.txt",
        "requirements-f5tts.txt",
        "requirements-indextts2.txt",
        "samples/.gitkeep",
    ]
    for rel in required:
        assert (ROOT / rel).exists(), f"Missing: {rel}"


def test_requirements_f5tts_contains_f5_tts():
    content = (ROOT / "requirements-f5tts.txt").read_text()
    assert "f5-tts" in content


def test_requirements_indextts2_contains_indextts():
    content = (ROOT / "requirements-indextts2.txt").read_text()
    assert "indextts" in content


def test_tts_cli_package_importable():
    spec = importlib.util.find_spec("tts_cli")
    assert spec is not None, "tts_cli package not found — run: pip install -e ."


def test_tts_cli_command_runs():
    result = subprocess.run(
        ["tts-cli", "--help"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, f"tts-cli --help exited with {result.returncode}"
    assert result.stdout.strip(), "tts-cli --help produced no stdout output"


def test_python_m_tts_cli_matches_command():
    cmd_result = subprocess.run(["tts-cli", "--help"], capture_output=True, text=True)
    mod_result = subprocess.run(
        [sys.executable, "-m", "tts_cli", "--help"], capture_output=True, text=True
    )
    assert mod_result.returncode == 0
    assert mod_result.stdout == cmd_result.stdout
