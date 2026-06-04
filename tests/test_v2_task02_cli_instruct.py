"""Harness for v2 Task 2 — --instruct CLI param + warning logic."""
import subprocess


def run_cli(*args, stdin_text=None):
    return subprocess.run(
        ["tts-cli", *args],
        capture_output=True, text=True, input=stdin_text,
    )


# AC-1: --help shows --instruct and cosyvoice2
def test_help_shows_instruct_and_cosyvoice2():
    result = run_cli("--help")
    assert result.returncode == 0
    assert "--instruct" in result.stdout
    assert "cosyvoice2" in result.stdout


# AC-2: cosyvoice2 + --emo-prompt → warning on stderr, does not exit before engine
def test_cosyvoice2_with_emo_prompt_warns():
    result = run_cli(
        "--engine", "cosyvoice2",
        "--voice-sample", "/dev/null",
        "--text", "hello",
        "--emo-prompt", "/dev/null",
    )
    assert "emo-prompt" in result.stderr.lower() or "not supported" in result.stderr.lower()
    # Should not exit with code 1 due to validation (may exit due to missing engine)
    assert result.returncode != 0  # engine not installed, but warning came first


# AC-3: f5tts + --instruct → warning on stderr
def test_f5tts_with_instruct_warns():
    result = run_cli(
        "--engine", "f5tts",
        "--voice-sample", "/dev/null",
        "--text", "hello",
        "--instruct", "speak happily",
    )
    assert "instruct" in result.stderr.lower()
    assert "not supported" in result.stderr.lower() or "f5tts" in result.stderr.lower()


# AC-4: indextts2 + --instruct → warning on stderr
def test_indextts2_with_instruct_warns():
    result = run_cli(
        "--engine", "indextts2",
        "--voice-sample", "/dev/null",
        "--text", "hello",
        "--instruct", "speak slowly",
    )
    assert "instruct" in result.stderr.lower()
    assert "not supported" in result.stderr.lower() or "indextts2" in result.stderr.lower()


# AC-5: existing behaviour unchanged (invalid engine still exits 2)
def test_invalid_engine_still_fails():
    result = run_cli("--engine", "badengine", "--voice-sample", "/dev/null", "--text", "hi")
    assert result.returncode == 2
