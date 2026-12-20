#!/usr/bin/env python3
"""First-to-Pass Even-Square Sum entry.

Reads the single case file in the input directory (MAKEFUN_INPUT_DIR,
falling back to /input): one line of space-separated decimal integers,
1 to 500,000 of them, each up to 1,000 digits, negatives included.
Writes the exact sum of the squares of the even integers, as one
decimal line, to the matching file in the output directory
(MAKEFUN_OUTPUT_DIR, falling back to /output).

Design notes:
  * Parity is read from each token's last byte, so odd integers --
    including 1,000-digit ones -- are never parsed at all. Only even
    tokens go through int(), which keeps the all-odd and few-even
    shapes at split-and-scan cost.
  * Squares and the running total use Python's exact big integers;
    no float or fixed-width arithmetic anywhere, so values past
    2^53 / 2^64 and 1,000-digit inputs stay exact. The answer is at
    most about 2,006 digits, inside the default int-to-text limit.
  * Repeated values are cached by token bytes: the repeats shape
    draws 200,000 integers from 30 distinct values, so each distinct
    even value is parsed and squared once and then counted.
    Counting is done with a dict of token -> multiplicity first,
    then one parse/square/multiply per distinct even token. For
    mostly-distinct inputs the dict pass is still linear and cheap
    next to big-integer parsing, and it bounds the expensive work
    by the number of distinct evens rather than total evens.
  * Zero and negative evens count (0 adds 0, -2 adds 4); odd
    integers of either sign are ignored; no evens means answer 0.
"""
import os
import sys

# Even last digits as byte values: '0' '2' '4' '6' '8'.
_EVEN_LAST = frozenset((48, 50, 52, 54, 56))


def solve(data):
    """Exact sum of squares of the even integers in whitespace-split bytes."""
    counts = {}
    for tok in data.split():
        if tok[-1] in _EVEN_LAST:
            counts[tok] = counts.get(tok, 0) + 1
    total = 0
    for tok, mult in counts.items():
        value = int(tok)
        total += mult * value * value
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(in_dir)
    name = sorted(names)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    sys.exit(main())
