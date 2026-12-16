"""The Printer's Defence — one first-person excuse, written to entry.txt."""

import os
import tempfile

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
    # Atomic write: stage the full content in a temp file inside the
    # output dir (same filesystem), then os.replace it into place so a
    # crash mid-write can never leave a half-written entry.txt behind.
    fd, tmp_path = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
            fh.flush()
            # Durability: force the staged bytes to disk before the
            # rename, so entry.txt is never visible with unwritten data.
            os.fsync(fh.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        # Never leave a stray temp file in the output dir on failure.
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
