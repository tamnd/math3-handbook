"""A2, Chapter 1, fig:fld-opening. The plane over the field F_3: nine points and the four lines through the origin.

Panel (a) draws the nine points (x, y) with x, y in {0, 1, 2}. A line through 0 is the set {t v : t in F_3} for a
nonzero v; the line is drawn as the real line through 0 in the direction v, cut into pieces that wrap around the
square, so that it meets the grid exactly at its three points. Each piece is straight and is drawn as one segment
between its ends. Panel (b) shows why the line of (1, 2) wraps: the
real line y = 2x meets the lattice points (0, 0), (1, 2), (2, 4), and (2, 4) is (2, 1) after the reduction mod 3.
The program checks that the four lines through 0 have three points each, meet only at 0, and cover the plane.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

P = 3
DIRS = [(1, 0), (0, 1), (1, 1), (1, 2)]
COLORS = ["series1", "series2", "series3", "series4"]
LINES = [{((t * a) % P, (t * b) % P) for t in range(P)} for a, b in DIRS]
assert all(len(L) == P for L in LINES)
assert all(L & M == {(0, 0)} for i, L in enumerate(LINES) for M in LINES[i + 1:])
assert set().union(*LINES) == {(x, y) for x in range(P) for y in range(P)}


def wrapped(a, b, lo=-0.5, hi=P - 0.5, n=2000):
    """The pieces of the real line t (a, b) reduced mod P into the square [lo, hi)^2."""
    ts = np.linspace(-3 * P, 3 * P, n * 6)
    pts = np.stack([ts * a, ts * b], axis=1)
    red = (pts - lo) % P + lo
    pieces, cur = [], [red[0]]
    for k in range(1, len(red)):
        if np.abs(red[k] - red[k - 1]).max() > 1:
            pieces.append(cur)
            cur = []
        cur.append(red[k])
    pieces.append(cur)
    out = []
    for piece in pieces:
        arr = np.array(piece)
        if len(arr) > 1 and np.ptp(arr, axis=0).max() > 1e-9:
            out.append(arr)
    return out


def straight(piece):
    """The two ends of a piece of a wrapped line, after a check that every sample of it lies on their segment."""
    a, b = piece[0], piece[-1]
    off = (piece[:, 0] - a[0]) * (b[1] - a[1]) - (piece[:, 1] - a[1]) * (b[0] - a[0])
    assert np.abs(off).max() < 1e-9
    return np.array([a, b])


ALT = ("Two panels. Left: a three by three grid of points, the plane over the field with three elements, with the "
       "origin at the bottom left. Four coloured lines pass through the origin: the bottom row, the left column, "
       "the main diagonal, and a line of slope 2 that leaves the top of the square and comes back at the bottom. "
       "Right: the real line y = 2x on a larger grid passes through (0, 0), (1, 2) and (2, 4); the point (2, 4) "
       "is moved down by 3 to (2, 1), the third point of the line in the left panel.")


@figure("a2-fld-opening", size=(FULL, 2.5), panels=2, ratios=(1, 1.15), share=False, alt=ALT)
def opening(a, b):
    a.rounded_rect(-0.5, -0.5, P - 0.5, P - 0.5, 0.05, color="light", width=style.GRID)
    for (dx, dy), col in zip(DIRS, COLORS):
        for piece in wrapped(dx, dy):
            a.path(straight(piece), color=col, width=style.CURVE)
    for x in range(P):
        for y in range(P):
            a.point((x, y), r=2.2)
    for k in range(P):
        a.label((k, -0.5), str(k), pos="below", size="footnotesize")
        a.label((-0.5, k), str(k), pos="left", size="footnotesize")
    a.label((P - 0.5, 0), r"t(1,0)", pos="right", color="series1", size="footnotesize")
    a.label((0, P - 0.5), r"t(0,1)", pos="above", color="series2", size="footnotesize")
    a.label((P - 0.5, P - 0.5), r"t(1,1)", pos="above right", color="series3", size="footnotesize")
    a.label((1.25, P - 0.5), r"t(1,2)", pos="above", color="series4", size="footnotesize")
    a.caption = "lines through 0"

    b.grid(-0.5, 2.5, -0.5, 4.5, step=1.0)
    b.rounded_rect(-0.5, -0.5, 2.5, 2.5, 0.05, color="muted", width=style.CTRL, dash="dashed")
    b.path([(-0.25, -0.5), (2.25, 4.5)], color="series4", width=style.CURVE)
    for x in range(3):
        for y in range(5):
            b.point((x, y), r=1.4, color="light")
    for p in [(0, 0), (1, 2), (2, 4)]:
        b.point(p, r=2.2, color="series4")
    b.point((2, 1), r=2.2)
    b.arrow((2.12, 3.75), (2.12, 1.25), color="muted", width=style.CTRL, label=r"-3", pos="right", at=0.3)
    b.label((2, 4), r"(2,4)", pos="left", size="footnotesize")
    b.label((1, 2), r"(1,2)", pos="left", size="footnotesize")
    b.label((2, 1), r"(2,1)", pos="below left", size="footnotesize")
    b.label((0, 0), r"(0,0)", pos="below right", size="footnotesize")
    b.label((0.0, 4.5), r"y = 2x", pos="right", color="series4", size="footnotesize")
    b.caption = "the line of (1, 2)"
