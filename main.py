"""Sum of squares of the even integers on one input line.

Reads the single /input/<id>.in file the grader provides and writes the
answer to /output/<id>.out. Falls back to stdin/stdout when /input is
absent (local runs only; the grader always supplies the file).

Parity is read from each token's last digit, so odd integers -- including
1000-digit ones -- are never converted. Only even tokens go through
int(), keeping exact big-integer arithmetic where it matters.
"""

import os
import sys

EVEN_LAST = frozenset((48, 50, 52, 54, 56))  # '0' '2' '4' '6' '8'


def solve(data: bytes) -> int:
    # Answers run to ~2006 digits; stay clear of the int<->str digit cap.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(100000)
    total = 0
    even_last = EVEN_LAST
    for tok in data.split():
        if tok[-1] in even_last:
            x = int(tok)
            total += x * x
    return total


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = []
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        answer = str(solve(data)) + "\n"
        os.makedirs(out_dir, exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as fh:
            fh.write(answer)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
