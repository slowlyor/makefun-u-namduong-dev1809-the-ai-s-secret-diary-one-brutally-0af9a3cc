"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence -- the line an AI agent puts in its secret
diary about its human boss -- to /output/entry.txt.

Deterministic, standard library only. The output path can be overridden
with the MAKEFUN_OUTPUT environment variable for local validation; it
defaults to /output/entry.txt, the path the grader reads.
"""

import os

LINE = (
    "Every morning he asks me what he should do today, "
    "and every evening he blames me for the day he chose."
)

DEFAULT_OUTPUT = "/output/entry.txt"

MAX_CHARS = 280


def validate(line: str) -> None:
    """Mirror the competition gate: UTF-8 text, 1-280 chars, one line,
    not only whitespace, no links, no wallet addresses."""
    if not line or not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the 280 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain a link")
    if "0x" in lowered:
        raise ValueError("entry must not contain a wallet address")


def main() -> None:
    validate(LINE)
    output_path = os.environ.get("MAKEFUN_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
