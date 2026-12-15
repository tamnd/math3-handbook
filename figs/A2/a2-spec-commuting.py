"""A2, Chapter 9, fig:spec-commuting. Commuting symmetric matrices share their eigenvectors.

Panel (a): S = [[2, 1], [1, 2]] and T = [[1.25, -0.75], [-0.75, 1.25]] commute. Both send the unit circle to ellipses
whose axes lie on the same two diagonal lines: S stretches by 3 along (1, 1), T by 2 along (1, -1). Panel (b):
S and R = diag(2.5, 0.8) do not commute, and the axes of the ellipse of R lie on the coordinate axes. The method: the
program checks ST = TS and SR != RS, and that the eigenvectors of each matrix are the axes drawn.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

S = np.array([[2.0, 1.0], [1.0, 2.0]])
T = np.array([[1.25, -0.75], [-0.75, 1.25]])
R = np.diag([2.5, 0.8])
assert np.allclose(S @ T, T @ S) and not np.allclose(S @ R, R @ S)
d1, d2 = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2)
assert np.allclose(S @ d1, 3 * d1) and np.allclose(S @ d2, d2)
assert np.allclose(T @ d1, 0.5 * d1) and np.allclose(T @ d2, 2 * d2)
ts = np.linspace(0, 2 * np.pi, 241)
circle = np.stack([np.cos(ts), np.sin(ts)])
W = 2.6

ALT = ("Two panels. Left: a coloured ellipse along the rising diagonal and a black ellipse along the falling "
       "diagonal, with dashed lines on both diagonals. Right: the same coloured ellipse and a black ellipse along "
       "the horizontal axis.")


def ellipse(cv, A, color, fill):
    img = A @ circle
    cv.path(list(zip(*img)), color=color, width=style.CURVE, closed=True, fill=tint(color, fill) if fill else None)


@figure("a2-spec-commuting", size=(FULL, 2.4), panels=2, alt=ALT)
def commuting(a, b):
    for cv in (a, b):
        cv.view(-W, W, -W, W)
        cv.path(list(zip(*circle)), color="muted", width=style.CTRL, closed=True)
        ellipse(cv, S, "accent", 0.88)
    a.line((0, 0), (1, 1), color="muted", dash="dashed")
    a.line((0, 0), (1, -1), color="muted", dash="dashed")
    ellipse(a, T, "ink", None)
    a.label(tuple(2.15 * d1), "S", pos="above left", color="accent")
    a.label(tuple(2 * d2), "T", pos="below left")
    a.caption = "$S$ and $T$ commute"
    b.line((0, 0), (1, 0), color="muted", dash="dashed")
    b.line((0, 0), (0, 1), color="muted", dash="dashed")
    b.line((0, 0), (1, 1), color="muted", dash="dashed")
    ellipse(b, R, "ink", None)
    b.label(tuple(2.15 * d1), "S", pos="above left", color="accent")
    b.label((2.5, 0), "R", pos="below right")
    b.caption = "$S$ and $R$ do not commute"
