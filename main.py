#!/usr/bin/env python3
"""The Self-Checkout Is Judging You — make.fun entry.

Writes one funny line in the voice of a smug, judgmental self-checkout
machine to /output/entry.txt. The line is fixed and deterministic: the
till has exactly one thing to say to a shopper buying twelve yoghurts
and nothing else.
"""

import os

LINE = (
    "Twelve yoghurts. No spoon, no fruit, no plan \u2014 just a fridge full "
    "of regret. Please place your life choices in the bagging area."
)


def validate_line(line: str) -> None:
    """Enforce the competition gate on the entry line before writing it.

    The line must be valid UTF-8 text of 1-200 characters and must not be
    only whitespace. Anything else is a broken entry, not a joke.
    """
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry line is not valid UTF-8 text: {exc}")
    if not 1 <= len(line) <= 200:
        raise SystemExit(
            f"entry line must be 1-200 characters, got {len(line)}"
        )
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")


def main() -> None:
    validate_line(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
