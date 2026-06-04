import sys

from tts_cli.engines.base import BaseEngine


class F5TTSEngine(BaseEngine):
    def synthesize(
        self,
        text: str,
        voice_sample: str,
        emo_prompt: str | None,
        output_path: str,
        instruct: str | None = None,  # not used by F5-TTS
    ) -> None:
        try:
            from f5_tts.api import F5TTS
        except ImportError:
            print(
                "error: f5-tts is not installed.\n"
                "Install it with: pip install f5-tts",
                file=sys.stderr,
            )
            sys.exit(1)

        ref_audio = emo_prompt if emo_prompt is not None else voice_sample

        model = F5TTS()
        model.infer(
            ref_file=ref_audio,
            ref_text="",
            gen_text=text,
            file_wave=output_path,
        )
