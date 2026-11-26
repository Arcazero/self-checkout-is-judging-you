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


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
