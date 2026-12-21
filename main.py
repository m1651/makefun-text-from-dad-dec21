#!/usr/bin/env python3
"""Text From Dad: write one dad text reply to /output/entry.txt."""

from pathlib import Path

# One reply, two dad problems: a phone he cannot operate and a
# money question he is happily passing to his wife. The full stop
# where a question mark belongs, and the signed sign-off, are the
# authenticity: no dad texts without signing it.
DAD_TEXT = (
    "How do I delete the photo of my thumb I just sent your mother. "
    "Also ask her about money, she hides it better. - Dad"
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(DAD_TEXT) <= MAX_CHARS:
        raise ValueError(f"dad text must be 1-{MAX_CHARS} characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(DAD_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
