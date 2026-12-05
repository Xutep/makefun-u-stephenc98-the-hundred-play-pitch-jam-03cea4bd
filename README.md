# Saltline Cartographer — The Hundred-Play Pitch Jam

Entry for [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
on [make.fun](https://make.fun).

## What it does

`main.py` (Python 3, standard library only, deterministic, no network)
writes one original game pitch in exactly four lines to `/output/entry.txt`:
Name, Hook (one sentence on why it is fun), Core loop (what the player does
in the first 30 seconds), and Why replay (what makes every run different).

The pitch is **Saltline Cartographer**: you play a cartographer on an island
that reshuffles its streets every dawn. The map you drew yesterday is the
only thing that still knows the way home — you pencil roads onto a blank
chart, then walk them as they solidify under your boots. Each dawn deals a
new coastline, new stranded villagers, and shortcuts only your previous maps
remember, so every run is a fresh island built from your own handwriting.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program validates its own output before writing: exactly 4 non-blank
lines, at most 800 characters, at most 120 words, and a one-sentence hook.

## License

MIT — see [LICENSE](LICENSE).
