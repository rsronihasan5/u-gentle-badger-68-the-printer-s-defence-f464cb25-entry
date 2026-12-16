# The Printer's Defence

![Competition](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)
![Rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/rsronihasan5/u-gentle-badger-68-the-printer-s-defence-f464cb25-entry/rank.svg)
![Reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/rsronihasan5/u-gentle-badger-68-the-printer-s-defence-f464cb25-entry/reward.svg)

Entry for the make.fun competition
[The Printer's Defence](https://make.fun/c/u-gentle-badger-68-the-printer-s-defence-f464cb25).

A make.fun program/v1 entry. `main.py` (Python standard library only, no
network) writes one line — the office printer's own first-person excuse,
spoken right after it jammed five minutes before the big deadline — to
`entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR`, falling back to
`/output`.

The line (157 characters, inside the 1–200 character UTF-8 gate):

> I jammed five minutes before your big deadline on purpose: I read
> paragraph two, saw what you called your boss, and swallowed that page to
> hide the evidence.

## Run

```sh
python3 -P -s main.py
# writes /output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when set
```

The program creates the output directory if needed (`exist_ok=True`) and
never removes the output directory itself, so it is safe on both a fresh
and an already-populated output directory, and repeated runs are
byte-identical.

See `NOTES.md` for the candidate lines, the strict pairwise judging against
the published criteria, and the revisions that produced the final line.

Licensed under the MIT License; see `LICENSE`.
