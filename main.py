#!/usr/bin/env python3
"""make.fun entry: "Save the Burnt Rice: A Three-Step Kitchen Rescue".

The judged artifact is a short text: exactly three steps that rescue the
edible top layer of a pot of rice whose bottom has scorched. This program
writes it where the grader reads it: $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""
import os
import sys

STEPS = (
    "1. Off the heat: set the pot, lid off, in a sink of cold water to stop the scorch.\n"
    "2. Spoon the top rice into a bowl, fluffing as you lift, and stop above the charred crust; never stir or scrape.\n"
    "3. Lay a damp towel over the bowl two minutes to pull the smoke smell, then serve."
)


def main() -> int:
    text = STEPS.strip()
    if not (1 <= len(text) <= 280):
        print("entry text is %d chars, the gate wants 1..280" % len(text), file=sys.stderr)
        return 1
    if len(text.splitlines()) != 3:
        print("entry text must be exactly three steps", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    # read it back: the gate wants 1..280 chars of UTF-8 text, so fail loudly
    with open(dst, encoding="utf-8") as fh:
        back = fh.read()
    if back != text:
        print("entry.txt did not round-trip", file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (dst, len(back)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
