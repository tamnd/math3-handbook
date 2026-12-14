"""S1, Chapter 3, fig:spread-rows. (a) Two rows of 7 counters; the white row is spread out, so it looks like more. (b) Matched one to one: they are equal.

Method: the two rows have the same number at two steps; in (b) counter k of one row is joined to counter k of the other, and both counts are checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

N = 7


def part(x0: float, label: str, lines: bool) -> str:
    o = ""
    a, pa = counter_row(N, x0, 1.3, 0.62, 0.24, 1)
    b, pb = counter_row(N, x0 - 0.45, 0.0, 0.8, 0.24, 2)
    if lines:
        for (x1, y1), (x2, y2) in zip(pa, pb):
            o += match_line(x1, y1 - 0.24, x2, y2 + 0.24)
    o += a + b
    check_count("pairs", len(list(zip(pa, pb))), N)
    o += text(x0 + 1.86, -0.75, label, "\\large")
    return o


def tikz() -> str:
    return scaled(part(0.6, "(a)", False) + part(7.4, "(b)", True), SCALE)
