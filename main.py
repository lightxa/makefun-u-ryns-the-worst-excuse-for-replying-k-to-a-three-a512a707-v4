#!/usr/bin/env python3
"""Reply-shaped excuse writer.

Builds one fixed excuse text for the make.fun bounty about replying
"k" to a three-paragraph message, and drops it into entry.txt.

The text itself never changes at runtime: it is a single constant below,
checked against the competition gate (1 to 280 characters) before anything
is written, so a bad edit fails loudly instead of shipping a bad file.
"""

import os
import sys


# The competition gate: entry.txt must hold 1 to 280 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280

# Fallback output folder when MAKEFUN_OUTPUT_DIR is not set.
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


class ExcuseText:
    """Holds the fixed excuse and knows how to validate it."""

    BODY = (
        "Your three paragraphs deserved a reply, so I wrote you one back, "
        "and then my phone died at 1% mid-sentence, and when it came back "
        "to life the only word that survived was k, standing there like "
        "the last cockroach after the apocalypse."
    )

    @classmethod
    def render(cls):
        """Return the excuse exactly as it must appear in entry.txt."""
        return cls.BODY

    @classmethod
    def gate_report(cls, text):
        """Return (ok, length) for the 1-280 character gate.

        Besides the length gate, the entry must be a single line with no
        leading or trailing whitespace: entry.txt holds the excuse exactly,
        so a stray newline or space would change what the judges read.
        """
        length = len(text)
        ok = (
            GATE_MIN_CHARS <= length <= GATE_MAX_CHARS
            and "\n" not in text
            and "\r" not in text
            and text == text.strip()
        )
        return ok, length


def resolve_output_dir():
    """Pick the output folder, honouring MAKEFUN_OUTPUT_DIR when set."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if chosen:
        return chosen
    return DEFAULT_OUTPUT_DIR


class EntryWriter:
    """Writes the validated excuse to entry.txt in the output folder."""

    def __init__(self, output_dir):
        self.output_dir = output_dir

    def destination(self):
        """Full path of the file this writer produces."""
        return os.path.join(self.output_dir, OUTPUT_FILENAME)

    def verify_written(self, target, text):
        """Read the file back and confirm it matches the text byte for byte."""
        with open(target, "r", encoding="utf-8", newline="") as handle:
            written = handle.read()
        if written != text:
            raise SystemExit("entry.txt does not match the validated text")
        return len(written)

    def write(self, text):
        """Gate-check the text, then write it byte for byte, no newline added."""
        ok, length = ExcuseText.gate_report(text)
        if not ok:
            raise SystemExit(
                "entry text is %d characters, outside the %d-%d gate"
                % (length, GATE_MIN_CHARS, GATE_MAX_CHARS)
            )
        os.makedirs(self.output_dir, exist_ok=True)
        target = self.destination()
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        self.verify_written(target, text)
        return target, length


def main(argv=None):
    """Render the excuse, self-check it against the gate, write it out."""
    _argv = list(sys.argv[1:] if argv is None else argv)
    if _argv:
        raise SystemExit("this entry takes no arguments")
    text = ExcuseText.render()
    writer = EntryWriter(resolve_output_dir())
    target, length = writer.write(text)
    print("wrote %s (%d characters)" % (target, length))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
