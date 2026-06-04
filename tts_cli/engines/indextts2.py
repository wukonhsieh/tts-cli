import sys

from tts_cli.engines.base import BaseEngine


class IndexTTS2Engine(BaseEngine):
    def synthesize(
        self,
        text: str,
        voice_sample: str,
        emo_prompt: str | None,
        output_path: str,
        instruct: str | None = None,  # not used by IndexTTS2
    ) -> None:
        try:
            from indextts.infer import IndexTTS
        except ImportError:
            print(
                "error: indextts is not installed.\n"
                "Install it with: pip install git+https://github.com/index-labs/indextts.git",
                file=sys.stderr,
            )
            sys.exit(1)

        # IndexTTS2 natively supports separate voice_prompt and emo_prompt
        model = IndexTTS()
        model.infer(
            audio_prompt=voice_sample,
            text=text,
            output_path=output_path,
            emo_prompt=emo_prompt,
        )
