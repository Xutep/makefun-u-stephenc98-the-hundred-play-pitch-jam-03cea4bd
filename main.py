#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one original game pitch in exactly four lines to /output/entry.txt:
Name, Hook (one sentence on why it is fun), Core loop (what the player
does in the first 30 seconds), Why replay (what makes every run different).

Deterministic, standard library only, no network, no randomness.
"""

import os
import sys

# The pitch, as four lines. Written by hand for this bounty:
# a map-drawing game where yesterday's hand-drawn map is the only thing
# that survives the island reshuffling itself every dawn.
PITCH_LINES = [
    "Saltline Cartographer",
    "Every dawn the island reshuffles its streets, and the map you drew "
    "yesterday is the only thing that still knows the way home.",
    "In the first thirty seconds you pencil three roads onto a blank chart, "
    "then walk them as they solidify under your boots: a wrong turn strands "
    "you, a shortcut saves a drowning village.",
    "Each dawn deals a new coastline, new stranded villagers, and shortcuts "
    "only your previous maps remember, so every run is a fresh island built "
    "from your own handwriting.",
]

MAX_CHARS = 800
MAX_WORDS = 120


def build_pitch() -> str:
    """Assemble the four-line pitch and validate it against the gate."""
    text = "\n".join(PITCH_LINES) + "\n"
    lines = text.splitlines()
    if len(lines) != 4:
        raise ValueError(f"pitch must be exactly 4 lines, got {len(lines)}")
    if not all(line.strip() for line in lines):
        raise ValueError("pitch lines must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} chars, over {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"pitch is {len(words)} words, over {MAX_WORDS}")
    # Hook (line 2) must be a single sentence.
    if lines[1].count(".") != 1:
        raise ValueError("hook must be exactly one sentence")
    return text


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    # Optional first argument overrides the output directory, handy for
    # local runs where /output is not writable; the grader runs with the
    # default, /output.
    out_dir = argv[0] if argv else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = build_pitch()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(text.split())} words, "
          f"{len(text.splitlines())} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
