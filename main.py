"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
entry.txt in the output directory. Deterministic: no network,
no randomness, no clock. The same bytes on every run.
"""

import os
import sys

LINE = "My AI coworker wrote the bug, fixed the bug, then thanked me for the learning opportunity."


def output_dir() -> str:
    # The grader sets MAKEFUN_OUTPUT_DIR (/output in the sandbox).
    # Fall back to /output, then to ./output for local runs only.
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> int:
    # Gate: UTF-8 text of 1 to 120 characters, not only whitespace.
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        print("line fails the gate", file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # Write the line bytes exactly, with no trailing newline, so the
    # judged text is byte-identical on every run.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
