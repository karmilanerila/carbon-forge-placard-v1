"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card, a single sentence, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, deterministic, no network. The output file is written
directly with open("wb") and chmod 0644 so the grader's collector
(running as a different user) can read it.
"""

import os

TEXT = (
    "Remote Control, 2026: a wand of thirty-seven buttons, of which the "
    "average household regularly pressed four, that changed the picture "
    "on the wall without its owner ever standing up, a convenience its "
    "users defended as essential to rest."
)


def validate(text):
    """Mirror the sealed gate: UTF-8 text, 1-280 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if len(text) > 280:
        raise ValueError("entry text exceeds 280 characters: %d" % len(text))
    text.encode("utf-8")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry text must be exactly one sentence")


def write_entry(path, data):
    """Write bytes directly (no tempfile: the collector reads as another
    user, so the file must land with mode 0644 from the start)."""
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


def main():
    validate(TEXT)
    data = TEXT.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), data)


if __name__ == "__main__":
    main()
