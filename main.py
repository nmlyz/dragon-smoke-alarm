"""One-line sales pitch: a smoke alarm sold to a dragon.

Writes the pitch to /output/entry.txt as UTF-8 text of 1-199
characters, exactly as the competition gate requires.
"""

import os

LINE = (
    "Smoke alarm, $14.99, 10-year battery: dragons set off every alarm "
    "in the house just by breathing \u2014 this one only beeps when the "
    "toast burns."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 199):
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    # Self-check: what was written must read back byte-identical,
    # so two runs of this program produce the same file.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text + "\n":
        raise ValueError("written entry does not match the pitch")
    if not (1 <= len(written.rstrip("\n")) <= 199):
        raise ValueError("written entry fails the 1-199 character gate")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
