#!/usr/bin/env python3
"""Entry for 'The Worst Excuse for Replying k to a Three-Paragraph Message'.

Variant 4: the phone died at 1% mid-reply, and when it came back to life
the only word that survived was k, like the last cockroach after the
apocalypse. Writes a single one-line excuse to entry.txt in the output
directory. Pure standard library, deterministic, no network.
"""

import os

ENTRY = (
    "Your three paragraphs deserved a reply, so I wrote you one back, "
    "and then my phone died at 1% mid-sentence, and when it came back "
    "to life the only word that survived was k, standing there like the "
    "last cockroach after the apocalypse."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
