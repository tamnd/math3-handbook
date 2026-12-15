"""S7, Chapter 11, fig:nets-practice. Six patterns of six squares for exr:nets-which-fold and exr:nets-opposite, named P to U. The
squares of P have the letters A to F: A, B, C and D in a row, E above B, and F below D.

Method: folds() of s7_nets rolls a cube over each pattern. The asserts check the answer of exr:nets-which-fold (P, R and S
fold; Q, T and U do not), and the answer of exr:nets-opposite with opposite(): on P, A is opposite C, B is opposite D,
and E is opposite F.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, folds, kid, opposite, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PATS = {
    "P": [(0, 1), (1, 1), (2, 1), (3, 1), (1, 2), (3, 0)],
    "Q": [(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (3, 2)],
    "R": [(0, 2), (1, 2), (1, 1), (2, 1), (2, 0), (3, 0)],
    "S": [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)],
    "T": [(0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (3, 1)],
    "U": [(0, 0), (1, 0), (2, 0), (1, 1), (1, 2), (2, 2)],
}
assert [k for k, p in PATS.items() if folds(p)] == ["P", "R", "S"]
LET = dict(zip(PATS["P"], "ABCDEF"))
P = PATS["P"]
pairs = {(LET[a], LET[b]) for a in P for b in P if LET[a] < LET[b] and opposite(P, a, b)}
assert pairs == {("A", "C"), ("B", "D"), ("E", "F")}


@figure("s7-nets-practice", size=(FULL, 2.0), alt="Six patterns of six squares in two rows, named P, Q, R, S, T and U. The squares of P have the letters A to F.")
def nets_practice(c):
    kid(c)
    s = 0.62
    x0 = 0.0
    for k, (name, cells) in enumerate(PATS.items()):
        if k == 3:
            x0 = 0.0
        y0 = 0.0 if k < 3 else -4.6 * s
        for x, y in cells:
            square(c, x0 + x * s, y0 + y * s, s=s, fill=LIGHT, text=LET.get((x, y)) if name == "P" else None, size="small")
        c.text((x0 + 2 * s, y0 - 0.15), name, pos="below")
        x0 += 6.2 * s
