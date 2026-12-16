"""The Printer's Defence — one first-person excuse, written to entry.txt.

Default run writes the judged line to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output) and verifies the result on disk. Run manually with
--check to validate the line against the gate rules and print its
length without writing anything.
"""

import os
import sys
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
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-blank line")


def write_entry(output_dir: str) -> str:
    """Atomically write LINE + newline to entry.txt in output_dir.

    After the rename, re-read the file and verify it holds exactly the
    intended bytes; a truncated or corrupted entry must fail loudly
    here rather than be judged as-is.
    """
    if os.path.exists(output_dir) and not os.path.isdir(output_dir):
        raise NotADirectoryError(
            f"MAKEFUN_OUTPUT_DIR {output_dir!r} exists and is not a directory"
        )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    expected = (LINE + "\n").encode("utf-8")
    # Atomic write: stage the full content in a temp file inside the
    # output dir (same filesystem), then os.replace it into place so a
    # crash mid-write can never leave a half-written entry.txt behind.
    fd, tmp_path = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(expected)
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
    # Post-write verification: byte count and content must match
    # exactly, otherwise something outside this process interfered.
    with open(path, "rb") as fh:
        actual = fh.read()
    if actual != expected:
        raise IOError(
            f"entry.txt verification failed: wrote {len(expected)} bytes, "
            f"read back {len(actual)} bytes with different content"
        )
    return path


def main(argv: list[str]) -> int:
    check_line(LINE)
    if "--check" in argv:
        # Self-test mode (manual use only): validate and report, but
        # never touch the output dir, so checking cannot disturb a
        # real entry that is already in place.
        encoded = (LINE + "\n").encode("utf-8")
        print(f"ok: {len(LINE)} chars, {len(encoded)} bytes with newline")
        print(LINE)
        return 0
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(output_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
