"""Write the dog's one-line text message to /output/entry.txt."""

import sys
from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_NAME = "entry.txt"


def compose_message() -> str:
    opening = "i have watched your dating life from this couch since March. "
    verdict = "the one who stepped on my tail is banned. "
    ruling = "the cheese one stays. i decide."
    return opening + verdict + ruling


def main() -> int:
    message = compose_message()

    target = OUTPUT_DIR / OUTPUT_NAME
    target.parent.mkdir(parents=True, exist_ok=True)
    # Output contract: exactly one UTF-8 line (160 chars max) plus a newline.
    target.write_text(message + "\n", encoding="utf-8")
    return 0 if target.is_file() else 1


if __name__ == "__main__":
    sys.exit(main())
