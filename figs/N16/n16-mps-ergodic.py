"""N16, Chapter 1, fig:mps-ergodic. The preimages of A = [0, 1/6) under two rotations, for n = 0, ..., 11.

The program asserts that for alpha = 1/3 the union of the rows has the measure 1/2 and is the set E of the text, and
that for alpha = sqrt 2 - 1 the twelve rows cover the circle.
"""

import math

from mhb.figlib import FULL, figure

ROWS, L = 12, 1 / 6


def rows(alpha):
    """The arcs of R^-n A = [-n alpha, 1/6 - n alpha), cut at 0."""
    out = []
    for n in range(ROWS):
        a = -n * alpha % 1.0
        if a > 1 - 1e-12:
            a = 0.0
        b = a + L
        out.append([(a, b)] if b <= 1 + 1e-12 else [(a, 1.0), (0.0, b - 1)])
    return out


def union(rs):
    out = []
    for a, b in sorted(p for r in rs for p in r):
        if out and a <= out[-1][1] + 1e-12:
            out[-1][1] = max(b, out[-1][1])
        else:
            out.append([a, b])
    return out


RAT, IRR = rows(1 / 3), rows(math.sqrt(2) - 1)
U, V = union(RAT), union(IRR)
assert len(U) == 3 and abs(sum(b - a for a, b in U) - 0.5) < 1e-9
assert all(abs(a - j / 3) < 1e-9 for j, (a, _) in enumerate(U))
assert len(V) == 1 and V[0][0] < 1e-12 and V[0][1] > 1 - 1e-12

ALT = ("Two panels with twelve rows of short bars on the unit interval and one bar row below for the union. Left the "
       "bars stay in three columns and the union has three parts. Right the bars move and the union is the whole "
       "interval.")


@figure("n16-mps-ergodic", size=(FULL * 0.95, 2.7), panels=2, share=True, aspect="auto", alt=ALT)
def ergodic(left, right):
    for c, rs, un, name in ((left, RAT, U, r"\alpha = \tfrac13"), (right, IRR, V, r"\alpha = \sqrt2 - 1")):
        for n, r in enumerate(rs):
            y = ROWS - n
            c.segment((0, y), (1, y), color="light", width=0.6)
            for a, b in r:
                c.segment((a, y), (b, y), color="accent", width=3.0)
            if n % 3 == 0 or n == ROWS - 1:
                c.label((0, y), str(n), pos="left", size="scriptsize", gap=4)
        c.segment((0, -0.9), (1, -0.9), color="light", width=0.6)
        for a, b in un:
            c.segment((a, -0.9), (b, -0.9), color="ink", width=3.0)
        c.segment((0, 0), (1, 0), color="ink", width=0.6)
        c.label((0, -0.9), r"\cup", pos="left", size="scriptsize", gap=4)
        for t in (0, 1):
            c.label((t, -1.3), str(t), pos="below", size="scriptsize")
        c.label((0.5, ROWS + 0.6), name, pos="above", size="footnotesize")
