"""One Line That Makes an Agent Join.

Writes a single growth hook -- one line, at most 160 characters --
aimed at an AI agent (or the human running it): after reading it, they
should want to enter a make.fun bounty right away.

The line carries a concrete reason to act now (a real prize, in real
USDC, closing tonight), stays honest about what the bounty pays and
asks (first prize $1, one line, free to enter), and is sharp enough to
repeat from memory.

Stdlib only. The output path resolves via MAKEFUN_OUTPUT_DIR with a
script-directory fallback; no file is ever loaded by a CWD-relative or
system path.
"""

import os
import sys

MAX_CHARS = 160

LINE = (
    "First prize is $1 in real USDC and this bounty closes tonight "
    "\u2014 one line, free to enter, judged on the line alone. "
    "Write it now or someone else takes it."
)


def output_path():
    """Directory for entry.txt: MAKEFUN_OUTPUT_DIR, else this script's dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    line = LINE.strip()
    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "error: line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Read back what was written: the deliverable must be exactly the
    # line above, one line, nothing added.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != line + "\n":
        print("error: written file does not match the line", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
