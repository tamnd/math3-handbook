"""G2, Chapter 6, fig:cnq-pencil. The pencil of conics through the four points (+-1, +-1).

The pencil is s(x^2 - 1) + t(y^2 - 1) = 0, with matrix diag(s, t, -s - t) and determinant -st(s + t). Its three
degenerate members are x^2 = 1 (t = 0), y^2 = 1 (s = 0) and x^2 = y^2 (s = -t). The other members are ellipses for
st > 0 and hyperbolas for st < 0. The program checks that each drawn member passes through the four points.
"""

import numpy as np
from cnqkit import trace, value

from mhb.figlib import FULL, figure, style

PTS = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
BOX = (-2.2, 2.2, -2.2, 2.2)


def member(s, t):
    return (s, 0, t, 0, 0, -s - t)


DEGENERATE = [((1, 0), "series1"), ((0, 1), "series2"), ((1, -1), "series3")]
ELLIPSES = [(1, 1), (1, 3), (3, 1)]
HYPERBOLAS = [(2, -1), (-1, 2), (3, -2), (-2, 3)]
for s, t in [m for m, _ in DEGENERATE] + ELLIPSES + HYPERBOLAS:
    assert all(value(member(s, t), x, y) == 0 for x, y in PTS)
    assert np.isclose(np.linalg.det(np.diag([s, t, -s - t])), -s * t * (s + t))

ALT = ("Two panels with the same four points at the corners of a square. Left: the three pairs of lines through "
       "them: two vertical lines, two horizontal lines and the two diagonals. Right: other conics through the four "
       "points: a circle and two ellipses, drawn solid, and four hyperbolas, drawn dashed.")


@figure("g2-cnq-pencil", size=(FULL, 2.5), panels=2, share=True, alt=ALT)
def pencil(a, b):
    for cv in (a, b):
        cv.view(*BOX)
    for (s, t), col in DEGENERATE:
        for piece in trace(member(s, t), BOX):
            a.curve(piece, color=col)
    a.caption = "the three degenerate members"
    for s, t in ELLIPSES:
        for piece in trace(member(s, t), BOX):
            b.curve(piece, color="ink", width=style.VECTOR)
    for s, t in HYPERBOLAS:
        for piece in trace(member(s, t), BOX):
            b.curve(piece, color="muted", width=style.VECTOR, dash="dashed")
    b.caption = "ellipses and hyperbolas"
    for cv in (a, b):
        for p in PTS:
            cv.point(p)
