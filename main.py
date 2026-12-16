"""The Funniest One-Line Excuse for Being Late.

Writes one short, sendable excuse to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

EXCUSE = (
    "Sorry I'm late — my cat claimed my clean shirt, so we negotiated "
    "which of us is actually going to work today. On my way now!"
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, not only white space.
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 140
    assert EXCUSE.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
