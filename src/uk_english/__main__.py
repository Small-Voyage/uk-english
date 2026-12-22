"""The ``uk-english`` command: check text files, or rewrite them with --write."""

import argparse
import sys
from pathlib import Path

from .converter import Converter


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="uk-english",
        description="Find American spellings in text, Markdown and HTML files. With no file, "
        "convert standard input to standard output.",
        epilog="Exit code: 0 nothing found (or everything converted), 1 American spellings found, 2 error.",
    )
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("-w", "--write", action="store_true", help="rewrite the files instead of reporting")
    parser.add_argument("--contextual", action="store_true", help="also change program, dialog, analog and vacation")
    parser.add_argument("--ignore", action="append", default=[], metavar="WORD", help="leave this word alone (repeatable)")
    parser.add_argument("--name", action="append", default=[], metavar="NAME", help="proper name to keep (repeatable)")
    args = parser.parse_args(argv)
    converter = Converter(contextual=args.contextual, ignore=args.ignore, names=args.name)

    if not args.files:
        if args.write:
            parser.error("--write needs at least one file")
        sys.stdout.write(converter.convert(sys.stdin.read()))
        return 0

    found = failed = False
    for path in args.files:
        try:
            # Bytes, so that line endings survive the round trip.
            text = path.read_bytes().decode("utf-8")
            findings = converter.find(text)
            if not findings:
                continue
            if args.write:
                path.write_bytes(converter.convert(text).encode("utf-8"))
                print(f"{path}: {len(findings)} changed")
                continue
        except (OSError, UnicodeDecodeError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            failed = True
            continue
        found = True
        for item in findings:
            line = text.count("\n", 0, item.start) + 1
            column = item.start - text.rfind("\n", 0, item.start)
            print(f"{path}:{line}:{column}: {item.us} -> {item.uk}")
    return 2 if failed else int(found)


if __name__ == "__main__":
    sys.exit(main())
