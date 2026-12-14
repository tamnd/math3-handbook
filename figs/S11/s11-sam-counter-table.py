"""S11, Chapter 4, fig:sam-counter-table. (a + b)^2 and a^2 + b^2 for five pairs (a, b), computed here. They agree
when a = 0 or b = 0 (framed, checked) and differ in the other columns, which are counterexamples."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

PAIRS = [(0, 5), (4, 0), (1, 1), (3, 2), (-1, 1)]


def tikz() -> str:
    r1 = [(a + b) ** 2 for a, b in PAIRS]
    r2 = [a * a + b * b for a, b in PAIRS]
    rows = [["a"] + [num(a) for a, _ in PAIRS], ["b"] + [num(b) for _, b in PAIRS],
            ["(a + b)^2"] + [num(v) for v in r1], ["a^2 + b^2"] + [num(v) for v in r2]]
    same = {j + 1 for j in range(len(PAIRS)) if r1[j] == r2[j]}
    assert same == {1, 2}
    mark = {(i, j) for i in (2, 3) for j in same}
    shade = {(i, j) for i in (2, 3) for j in range(1, len(PAIRS) + 1) if j not in same}
    out = table(0, 0, rows, [2.0] + [0.9] * len(PAIRS), shade=shade, mark=mark)
    out += text(2.0 + 0.9, -2.6, "the same", size="\\small")
    out += text(2.0 + 0.9 * 3.5, -2.6, "counterexamples", size="\\small")
    return out
