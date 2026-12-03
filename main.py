"""One-Star Earth: An Alien's Verdict.

Writes a single short text -- a one-star review of planet Earth as filed
by a disappointed alien tourist -- to $MAKEFUN_OUTPUT_DIR/entry.txt.

Python 3.13, standard library only, no network, fully deterministic:
the text is fixed, so every run writes exactly the same file.
"""

import os
import re
import sys

TEXT = (
    "The locals queue for forty minutes to buy hot, bitter water, "
    "then carry it around like a small, scalding pet. "
    "One star; I came for the views and left with a third-degree "
    "burn and no refund policy."
)

MAX_CHARS = 250
MAX_SENTENCES = 2


def sentence_count(text):
    """Count sentences by their terminal punctuation."""
    return len(re.findall(r"[.!?]", text))


def validate(text):
    """Enforce the competition gate before writing anything."""
    if not text:
        raise ValueError("entry text is empty")
    if text != text.strip():
        raise ValueError("entry text has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single block, no line breaks")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    sentences = sentence_count(text)
    if sentences < 1 or sentences > MAX_SENTENCES:
        raise ValueError(
            "entry text has %d sentences, must be 1 to %d"
            % (sentences, MAX_SENTENCES)
        )


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
