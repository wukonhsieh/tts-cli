import sys
import tempfile
import time
from pathlib import Path

from tts_cli.cli import build_parser, resolve_text, validate
from tts_cli.engines import get_engine
from tts_cli.output import maybe_convert


def main():
    parser = build_parser()
    args = parser.parse_args()

    text = resolve_text(args)
    validate(args, text)

    # Cross-parameter warnings (before engine load)
    if args.engine == "cosyvoice2" and args.emo_prompt:
        print(
            "warning: --emo-prompt is not supported by cosyvoice2 and will be ignored",
            file=sys.stderr,
        )
    if args.engine != "cosyvoice2" and args.instruct:
        print(
            f"warning: --instruct is not supported by {args.engine} and will be ignored",
            file=sys.stderr,
        )

    engine = get_engine(args.engine)

    # Determine actual synthesis output path (always WAV at this stage)
    if args.fmt == "mp3":
        tmp_fd, wav_path = tempfile.mkstemp(suffix=".wav")
        import os; os.close(tmp_fd)
    else:
        wav_path = args.output

    print(
        f"[tts-cli] engine={args.engine} text_len={len(text)} output={args.output}",
        file=sys.stderr,
    )

    t0 = time.monotonic()
    engine.synthesize(text, args.voice_sample, args.emo_prompt, wav_path, instruct=args.instruct)
    elapsed = time.monotonic() - t0

    maybe_convert(wav_path, args.output, args.fmt)

    print(f"[tts-cli] done in {elapsed:.2f}s → {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
