from tts_cli.engines.base import BaseEngine
from tts_cli.engines.f5tts import F5TTSEngine


class _IndexTTS2Placeholder(BaseEngine):
    def synthesize(self, text, voice_sample, emo_prompt, output_path):
        raise NotImplementedError("indextts2 engine not yet implemented — coming in Task 4")


def get_engine(name: str) -> BaseEngine:
    if name == "f5tts":
        return F5TTSEngine()
    if name == "indextts2":
        return _IndexTTS2Placeholder()
    raise ValueError(f"Unknown engine: {name}")
