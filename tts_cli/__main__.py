import sys
from tts_cli.cli import build_parser, resolve_text, validate


def main():
    parser = build_parser()
    args = parser.parse_args()

    text = resolve_text(args)
    validate(args, text)

    # ENGINE_CALL — replaced by Task 3 / Task 4
    raise NotImplementedError(f"engine not yet implemented: {args.engine}")


if __name__ == "__main__":
    main()
