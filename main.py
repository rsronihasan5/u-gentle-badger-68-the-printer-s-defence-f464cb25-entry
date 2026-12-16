"""The Printer's Defence — one first-person excuse, written to entry.txt."""

import os

LINE = (
    "I jammed five minutes before your big deadline on purpose: "
    "I read paragraph two, saw what you called your boss, "
    "and swallowed that page to hide the evidence."
)


def check_line(line: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-200")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")


def main() -> None:
    check_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
