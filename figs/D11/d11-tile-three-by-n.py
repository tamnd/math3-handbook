"""D11, Chapter 8, fig:tile-three-by-n. The two kinds of boards in the recurrence for the 3 by n board.

f(n) counts the domino tilings of the 3 by n board, and g(n) the tilings of the 3 by n board less its top left
square. Left: the three ways to cover the left column of the full board, which leave a full board of n - 2 columns or
a board of n - 1 columns less a corner. Right: the two ways to cover the left column of the board less a corner. The
method: the program counts f and g by a search for n up to 10, checks f(n) = f(n - 2) + 2 g(n - 1) and
g(n) = f(n - 1) + g(n - 2), checks f(n) = 4 f(n - 2) - f(n - 4), and checks that the tilings of the 3 by 6 board split
by their left column as 11 + 15 + 15.
"""

import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import domino_tilings, square  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402


def full(n):
    return [(x, y) for x in range(n) for y in range(3)]


def cut(n):
    return [p for p in full(n) if p != (0, 2)]


F = [len(domino_tilings(full(n))) for n in range(11)]
G = [None] + [len(domino_tilings(cut(n))) for n in range(1, 11)]
assert F[:7] == [1, 0, 3, 0, 11, 0, 41] and G[1:6] == [1, 0, 4, 0, 15]
for n in range(2, 11):
    assert F[n] == F[n - 2] + 2 * G[n - 1]
for n in range(3, 11):
    assert G[n] == F[n - 1] + G[n - 2]
for n in range(4, 11):
    assert F[n] == 4 * F[n - 2] - F[n - 4]


def left_column(t):
    return tuple(sorted(tuple(sorted(d)) for d in t if any(p[0] == 0 for p in d)))


SPLIT = Counter(left_column(t) for t in domino_tilings(full(6)))
assert sorted(SPLIT.values()) == [11, 15, 15]

# The pictures: the dominoes placed at the left, as pairs of cells, and the label of what remains.
CASES_F = [([[(0, 0), (1, 0)], [(0, 1), (1, 1)], [(0, 2), (1, 2)]], "f(n - 2)"),
           ([[(0, 0), (0, 1)], [(0, 2), (1, 2)]], "g(n - 1)"),
           ([[(0, 0), (1, 0)], [(0, 1), (0, 2)]], "g(n - 1)")]
CASES_G = [([[(0, 0), (0, 1)]], "f(n - 1)"),
           ([[(0, 1), (1, 1)], [(0, 0), (1, 0)], [(1, 2), (2, 2)]], "g(n - 2)")]
for doms, _ in CASES_F:
    assert left_column(doms) in SPLIT
for doms, _ in CASES_F + CASES_G:
    assert all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in doms)

S, W = 0.22, 5
ALT = ("Left: three boards of three rows, the right end drawn open. Each shows a way to cover the left column of the "
       "full board by dominoes, shaded: three horizontal dominoes, leaving f(n - 2); a vertical domino at the bottom "
       "and a horizontal one at the top, leaving g(n - 1); a horizontal domino at the bottom and a vertical one at "
       "the top, leaving g(n - 1). Right: two boards with the top left square missing: a vertical domino, leaving "
       "f(n - 1); or two horizontal dominoes and a third one forced in the top row, leaving g(n - 2).")


def picture(c, x0, doms, label, missing=False):
    for x in range(W):
        for y in range(3):
            if missing and (x, y) == (0, 2):
                continue
            square(c, x0, 0, (x, y), S, color="light")
    for d in doms:
        for p in d:
            square(c, x0, 0, p, S, fill=tint("accent", 0.55), color="light")
        xs, ys = [p[0] for p in d], [p[1] for p in d]
        c.polygon([(x0 + min(xs) * S, min(ys) * S), (x0 + (max(xs) + 1) * S, min(ys) * S),
                   (x0 + (max(xs) + 1) * S, (max(ys) + 1) * S), (x0 + min(xs) * S, (max(ys) + 1) * S)],
                  color="ink", width=1.1)
    outline = [(x0 + W * S, 0), (x0, 0), (x0, (2 if missing else 3) * S)]
    if missing:
        outline += [(x0 + S, 2 * S), (x0 + S, 3 * S)]
    outline += [(x0 + W * S, 3 * S)]
    c.path(outline, color="ink", width=1.1)
    c.label((x0 + W * S / 2, -0.05), label, pos="below", size="footnotesize")


@figure("d11-tile-three-by-n", size=(FULL, 1.3), panels=2, alt=ALT)
def three_by_n(left, right):
    step = W * S + 0.25
    for k, (doms, lab) in enumerate(CASES_F):
        picture(left, k * step, doms, lab)
    for k, (doms, lab) in enumerate(CASES_G):
        picture(right, k * step, doms, lab, missing=True)
