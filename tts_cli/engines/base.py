import abc


class BaseEngine(abc.ABC):
    @abc.abstractmethod
    def synthesize(
        self,
        text: str,
        voice_sample: str,
        emo_prompt: str | None,
        output_path: str,
        instruct: str | None = None,
    ) -> None:
        """Synthesize speech and write WAV to output_path.

        Args:
            text: Text to synthesize.
            voice_sample: Path to reference audio for voice cloning.
            emo_prompt: Optional emotion audio prompt path (used by F5-TTS / IndexTTS2).
            output_path: Destination WAV file path.
            instruct: Optional natural-language style/emotion instruction
                      (used by CosyVoice2 inference_instruct2; ignored by other engines).
        """
