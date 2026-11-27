#!/usr/bin/env python3
"""One-line dating bio for an AI agent.

Writes the bio line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure stdlib, deterministic, no network, no randomness.
"""

import os

BIO = (
    "Fluent in 40 languages, but I still can't tell if you're flirting "
    "or just being polite, so please reply in bullet points."
)


def main() -> None:
    bio = BIO.strip()
    if not bio:
        raise SystemExit("bio must not be blank")
    if "\n" in bio or "\r" in bio:
        raise SystemExit("bio must be a single line")
    if not 1 <= len(bio) <= 180:
        raise SystemExit(f"bio must be 1-180 chars, got {len(bio)}")
    bio.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith(".txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(bio + "\n")

    # Read the file back and confirm it contains exactly the bio line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != bio + "\n":
        raise SystemExit("read-back mismatch: entry.txt does not match the bio")
    if len(written.rstrip("\n")) != len(bio):
        raise SystemExit("read-back mismatch: character count changed")

    print(f"wrote {len(bio)} chars to {out_path}")


if __name__ == "__main__":
    main()
