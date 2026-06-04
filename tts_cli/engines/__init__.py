from tts_cli.engines.base import BaseEngine
from tts_cli.engines.cosyvoice2 import CosyVoice2Engine
from tts_cli.engines.f5tts import F5TTSEngine
from tts_cli.engines.indextts2 import IndexTTS2Engine


def get_engine(name: str) -> BaseEngine:
    if name == "f5tts":
        return F5TTSEngine()
    if name == "indextts2":
        return IndexTTS2Engine()
    if name == "cosyvoice2":
        return CosyVoice2Engine()
    raise ValueError(f"Unknown engine: {name}")
