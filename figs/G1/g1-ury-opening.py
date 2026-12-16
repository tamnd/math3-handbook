"""G1, Chapter 7, fig:ury-opening. A Urysohn function on a grid of pixels, from the dyadic construction.

The sets are those of examples/G1/urysohn: A is a disc and B is a small disc inside a ring. The program runs the
construction of alg:ury-dyadic to depth 3 (urykit, the same steps as the Go program) and shades each pixel by its
value k/8, from white for 0 to the darkest tint for 1, and fills B in grey. It draws the edges of A and B. It checks the facts of the Go
tests: f = 0 on A, f = 1 on B, each U[k] well inside U[k + 1], and neighbours at most 1/8 apart.
"""

from urykit import A, B, H, W, boundary, check, runs

from mhb.figlib import FULL, figure


def cell_row(x0, x1, y):
    """A run of pixels as a rectangle, a little taller so that the rows overlap and leave no seams."""
    lo, hi = max(y - 0.3, 0), min(y + 1.3, H)
    return [(x0, lo), (x1, lo), (x1, hi), (x0, hi)]

N = 3
LEV, U = check(N)
M = 2 ** N
ALT = ("A wide box of pixels. On the left a white disc A. On the right a small grey disc and a grey ring round it, "
       "together the set B. The box is shaded in bands from white near A to dark near B. The bands curve round A "
       "and cross the middle of the box; the inside of the ring and a wide strip round it have the darkest shade.")


@figure("g1-ury-opening", size=(FULL, 2.15), alt=ALT)
def opening(c):
    c.view(-1, W + 1, -1, H + 1)
    for k in range(1, M + 1):
        for x0, x1, y in runs(LEV == k):
            c.region(cell_row(x0, x1, y), color="accent",
                     k=0.95 - 0.8 * k / M)
    for x0, x1, y in runs(B):
        c.region(cell_row(x0, x1, y), color="ink", k=0.4)
    for mask in (A, B):
        for p, q in boundary(mask):
            c.segment(p, q, color="ink", width=0.6)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], color="muted", width=0.5)
    c.label((30.5, 30.5), "A", pos="center", size="footnotesize")
    c.label((88.5, 30.5), "B", pos="center", size="footnotesize", color="white")
