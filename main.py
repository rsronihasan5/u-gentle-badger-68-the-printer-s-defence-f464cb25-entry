"""The Printer's Defence — one first-person excuse, written to entry.txt."""

import os

LINE = (
    "I jammed five minutes before your big deadline on purpose: "
    "I read paragraph two, saw what you called your boss, "
    "and swallowed that page to hide the evidence."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
