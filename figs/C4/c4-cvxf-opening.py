"""C4, Chapter 2, fig:cvxf-opening. The sum of the distances f(x) = |x - 1| + |x - 2| + |x - 6| from a well at x to
three villages at 1, 2 and 6 on a road.

The graph is a broken line with the slopes -3, -1, 1, 3 and the corners at 1, 2 and 6; the region above it, the
epigraph, is tinted. The minimum is f(2) = 5 at the middle village. The five lines through (2, 5) with the slopes -1,
-1/2, 0, 1/2 and 1 lie below the graph, since the slopes of the two pieces at 2 are -1 and 1; the horizontal one
shows f >= 5. The program checks the slopes, the minimum and that each line stays below the graph on a fine grid."""

import numpy as np

from mhb.figlib import WIDE, figure

V = (1, 2, 6)
X0, X1, Y1 = 0.0, 6.6, 11.0
SLOPES = (-1, -0.5, 0, 0.5, 1)


def f(x):
    return sum(abs(x - v) for v in V)


assert f(2) == 5 and abs(min(f(x) for x in np.linspace(X0, X1, 6601)) - 5) < 1e-12
assert [f(b) - f(a) for a, b in ((0, 1), (1, 2), (2, 3), (6, 7))] == [-3, -1, 1, 3]
GRID = np.linspace(X0, X1, 6601)
for s in SLOPES:
    assert all(f(x) >= 5 + s * (x - 2) - 1e-12 for x in GRID)

ALT = ("A broken line, the graph of the sum of the distances to 1, 2 and 6, with the region above it tinted. It falls "
       "steeply to x = 1, more slowly to its lowest point (2, 5), then rises to x = 6 and more steeply after. Five "
       "thin lines pass through (2, 5) with slopes from -1 to 1, all below the graph; the middle one is horizontal.")


@figure("c4-cvxf-opening", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def opening(c):
    c.view(X0 - 0.4, X1 + 0.6, -0.8, Y1 + 0.4)
    c.axes(X0, X1, 0, Y1, xlabel="x", ylabel="", xticks=[1, 2, 6], yticks=[5, 10], origin=(0, 0))
    pts = [(x, f(x)) for x in (X0, 1, 2, 6, X1)]
    c.region(pts + [(X1, Y1), (X0, Y1)], color="accent", k=0.88)
    for s in SLOPES:
        # each line from the y-axis to x = X1 + 0.4, cut where it leaves the strip 0 <= y <= Y1
        xa, xb = X0, X1 + 0.4
        if s < 0:
            xb = min(xb, 2 + 5 / -s)
        ends = [(x, 5 + s * (x - 2)) for x in (xa, xb)]
        assert all(0 <= y <= Y1 for _, y in ends)
        c.segment(*ends, color="ink" if s == 0 else "muted", width=0.8 if s == 0 else 0.5)
    c.curve(pts)
    for v in V:
        c.point((v, 0), color="ink", r=1.6)
    c.point((2, 5), label="(2, 5)", pos="below", color="accent")
    c.label((4.6, 8.2), "f", pos="left", color="accent")
