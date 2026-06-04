import os
import sys

from tts_cli.engines.base import BaseEngine

_DEFAULT_MODEL_DIR = "pretrained_models/CosyVoice2-0.5B"


class CosyVoice2Engine(BaseEngine):
    def synthesize(
        self,
        text: str,
        voice_sample: str,
        emo_prompt: str | None,
        output_path: str,
        instruct: str | None = None,
    ) -> None:
        # Lazy imports: cosyvoice and torchaudio
        try:
            import torchaudio
        except ImportError:
            print(
                "error: torchaudio is not installed (required for CosyVoice2).\n"
                "Install it with: pip install torchaudio",
                file=sys.stderr,
            )
            sys.exit(1)

        try:
            from cosyvoice.cli.cosyvoice import CosyVoice2
        except ImportError:
            print(
                "error: cosyvoice is not installed.\n"
                "Install CosyVoice2 by cloning:\n"
                "  git clone --recursive https://github.com/FunAudioLLM/CosyVoice.git\n"
                "  cd CosyVoice && pip install -r requirements.txt\n"
                "Then ensure CosyVoice/ is on your PYTHONPATH.",
                file=sys.stderr,
            )
            sys.exit(1)

        model_dir = os.environ.get("COSYVOICE_MODEL_DIR", _DEFAULT_MODEL_DIR)
        model = CosyVoice2(model_dir)

        # Load and resample voice_sample to 16kHz mono
        waveform, sr = torchaudio.load(voice_sample)
        if sr != 16000:
            resampler = torchaudio.transforms.Resample(orig_freq=sr, new_freq=16000)
            waveform = resampler(waveform)
        if waveform.shape[0] > 1:
            waveform = waveform.mean(dim=0, keepdim=True)
        prompt_speech_16k = waveform

        # Inference routing
        if instruct is None:
            result_gen = model.inference_zero_shot(text, "", prompt_speech_16k)
        else:
            result_gen = model.inference_instruct2(text, instruct, prompt_speech_16k)

        # Collect and save output
        import torch
        chunks = [chunk["tts_speech"] for chunk in result_gen]
        audio = torch.cat(chunks, dim=-1)
        torchaudio.save(output_path, audio, model.sample_rate)
