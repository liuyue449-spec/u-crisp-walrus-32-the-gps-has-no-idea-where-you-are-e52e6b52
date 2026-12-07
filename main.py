"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke: a single line of dialogue in the voice of a GPS
unit speaking to a driver who is completely lost. The line is written to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The gate the sealed scorer applies is checked here first: /output/entry.txt
must be UTF-8 text of 1 to 200 characters, not only white space.
"""

import os

JOKE = "In 500 metres, keep straight, then ask a local. I am a satellite, not a miracle worker."


def validate(text: str) -> None:
    """Apply the scorer's gate: 1-200 chars, UTF-8, not only whitespace."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count("\n") > 0:
        raise ValueError("entry must be a single line")
    assert encoded.decode("utf-8") == text


def main() -> None:
    validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE.encode('utf-8'))} chars to {path}")


if __name__ == "__main__":
    main()
