#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt.

The rule targets environment drift: the bug that only shows up in
production, where the code is usually fine and the running config is
what actually differs from the repo.
"""

import os

RULE = (
    "When the bug only appears in production, diff the running config "
    "against the repo first: nine times out of ten the code is fine "
    "and the environment lied."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """The gate checks entry.txt as UTF-8 text of 1-200 chars, not
    whitespace-only, and the entry must be a single sentence."""
    assert text.strip(), "rule must not be whitespace-only"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"rule must be 1-{MAX_CHARS} chars, got {len(text)}"
    )
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"


def main() -> None:
    text = RULE.strip()
    validate(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Re-read and re-validate exactly what landed on disk.
    with open(path, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    validate(written)
    assert written == text, "written text differs from rule"
    print(f"Wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
