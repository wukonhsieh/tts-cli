import abc


class BaseEngine(abc.ABC):
    @abc.abstractmethod
    def synthesize(
        self,
        text: str,
        voice_sample: str,
        emo_prompt: str | None,
        output_path: str,
    ) -> None:
        """Synthesize speech and write WAV to output_path."""
