"""D11, Chapter 2, fig:ivt-inversions. The permutation 3 6 1 5 2 4 drawn as strings, one crossing for each inversion.

The top row holds the numbers 1 to 6 in order, the bottom row the permutation, and a string joins each number to
its place in the permutation. Two strings cross exactly when their numbers stand in the wrong order. The method: the
program counts the crossings of the straight strings by a test on their end points and checks that there are as
many as inversions, 8.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import inversions  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

P = [3, 6, 1, 5, 2, 4]
N = len(P)
PLACE = {v: k + 1 for k, v in enumerate(P)}
TOP, BOT = 1.3, 0.0


def cross(a, b):
    """Do the strings of a and b cross? They are straight segments from (a, TOP) to (PLACE[a], BOT)."""
    (x1, x2), (y1, y2) = (a, PLACE[a]), (b, PLACE[b])
    return (x1 - y1) * (x2 - y2) < 0


CROSS = [(a, b) for a, b in combinations(range(1, N + 1), 2) if cross(a, b)]
assert len(CROSS) == inversions(P) == 8
assert set(CROSS) == {(min(P[i], P[j]), max(P[i], P[j])) for i, j in combinations(range(N), 2) if P[i] > P[j]}

ALT = ("Two rows of six boxes. The top row holds 1 to 6 in order, the bottom row 3, 6, 1, 5, 2, 4. A straight string "
       "joins each number in the top row to the same number in the bottom row. Eight pairs of strings cross, one for "
       "each pair of numbers that stands in the wrong order. The crossing points are marked with dots; there are six "
       "dots, since the strings of 4, 5 and 6 all cross at one point.")

S = 0.36


def where(a, t):
    """The point at height fraction t on the string of a, 0 at the bottom row and 1 at the top row."""
    x0, x1 = (PLACE[a] - 0.5) * S * 2, (a - 0.5) * S * 2
    return (x0 + t * (x1 - x0), BOT + S / 2 + t * (TOP - BOT - S))


@figure("d11-ivt-inversions", size=(FULL, 1.6), alt=ALT)
def inv_fig(c):
    for k in range(N):
        x = 2 * k * S + S / 2
        for y, v in ((TOP - S / 2, k + 1), (BOT - S / 2, P[k])):
            c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="ink", width=0.5,
                      fill=tint("accent", 0.88))
            c.label((x + S / 2, y + S / 2), str(v), pos="center", size="footnotesize")
    for a in range(1, N + 1):
        c.segment(where(a, 0), where(a, 1), color="ink", width=0.6)
    for a, b in CROSS:
        (p0, p1), (q0, q1) = (where(a, 0), where(a, 1)), (where(b, 0), where(b, 1))
        d = (p1[0] - p0[0]) - (q1[0] - q0[0])
        t = (q0[0] - p0[0]) / d
        c.point(where(a, t), color="accent", r=1.8)
    c.text((2 * N * S + 0.2, TOP), "in order", pos="right", size="footnotesize")
    c.text((2 * N * S + 0.2, BOT), "permutation", pos="right", size="footnotesize")
    c.text((2 * N * S + 0.2, (TOP + BOT) / 2), "8 crossings", pos="right", size="footnotesize", color="accent")
