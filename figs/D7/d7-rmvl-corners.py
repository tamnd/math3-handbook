"""D7, Chapter 5, fig:rmvl-corners. A corner from three lines, and 11 points of [4] x [4] without a corner.

The program checks the three points of intersection, that the 11 points have no corner with d > 0, that the five corners
are disjoint, and that each of them has exactly one unmarked point.
"""

from mhb.figlib import FULL, figure, style

N, A, B, SUM = 6, 2, 2, 7
CORNER = [(A, B), (SUM - B, B), (A, SUM - A)]
assert CORNER == [(2, 2), (5, 2), (2, 5)]

ROWS = {4: ".###", 3: "##.#", 2: "#.##", 1: ".##."}
SET = {(i + 1, y) for y, row in ROWS.items() for i, s in enumerate(row) if s == "#"}
GRID = {(i, j) for i in range(1, 5) for j in range(1, 5)}


def corner(x, y, d):
    return {(x, y), (x + d, y), (x, y + d)}


assert len(SET) == 11
assert not any(corner(x, y, d) <= SET for x, y in GRID for d in range(1, 4))
FIVE = [(1, 1, 1), (3, 1, 1), (1, 3, 1), (3, 3, 1), (2, 2, 2)]
assert all(corner(*t) <= GRID and len(corner(*t) - SET) == 1 for t in FIVE)
assert len(set().union(*(corner(*t) for t in FIVE))) == 15

ALT = ("Left: a grid of 36 dots with thin vertical, horizontal and falling diagonal lines. The lines x = 2, y = 2 and "
       "x + y = 7 are thick, and the triangle that they form is shaded. Right: a grid of 16 places with 11 dots and 5 "
       "rings. Four small shaded triangles and one larger dashed triangle have their corners at 15 of the places, each "
       "with one ring.")


@figure("d7-rmvl-corners", size=(FULL, 2.8), panels=2, alt=ALT)
def corners(a, b):
    a.region(CORNER, color="accent", k=0.8)
    lo, hi = 0.6, N + 0.4
    for k in range(1, N + 1):
        a.segment((k, lo), (k, hi), color="light", width=style.CTRL)
        a.segment((lo, k), (hi, k), color="light", width=style.CTRL)
    for s in range(2, 2 * N + 1):
        x0, x1 = max(lo, s - hi), min(hi, s - lo)
        a.segment((x0, s - x0), (x1, s - x1), color="light", width=style.CTRL)
    a.segment((A, lo), (A, hi), color="accent", width=1.6)
    a.segment((lo, B), (hi, B), color="series1", width=1.6)
    a.segment((lo, SUM - lo), (hi, SUM - hi), color="series2", width=1.6)
    for i in range(1, N + 1):
        for j in range(1, N + 1):
            a.point((i, j), r=2.8 if (i, j) in CORNER else 1.2, color="ink" if (i, j) in CORNER else "muted")
    a.label((A, lo), "x=2", pos="below", color="accent")
    a.label((hi, B), "y=2", pos="right", color="series1")
    a.label((lo, SUM - lo), "x+y=7", pos="above", color="series2")

    for x, y, d in FIVE:
        t = [(x, y), (x + d, y), (x, y + d)]
        if d == 1:
            b.region(t, color="accent", k=0.75)
            b.path(t, color="accent", width=style.VECTOR, closed=True)
        else:
            b.path(t, color="series1", width=style.CURVE, dash="dashed", closed=True)
    for p in sorted(GRID):
        if p in SET:
            b.point(p, r=2.8)
        else:
            b.circle(p, 0.09, color="ink", fill="white", width=style.VECTOR)
    for k in range(1, 5):
        b.label((k, 0.62), str(k), pos="center", size="footnotesize")
        b.label((0.62, k), str(k), pos="center", size="footnotesize")
