from tts_cli.cli import build_parser, resolve_text, validate
from tts_cli.engines import get_engine


def main():
    parser = build_parser()
    args = parser.parse_args()

    text = resolve_text(args)
    validate(args, text)

    engine = get_engine(args.engine)
    engine.synthesize(text, args.voice_sample, args.emo_prompt, args.output)


if __name__ == "__main__":
    main()
