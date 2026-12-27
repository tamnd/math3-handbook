"""F8 Chapter 13, fig:omin-cells. Four cells in the plane: a point, a segment, a graph and a band.

The program checks that the lower curve of the band lies below the upper one and that the four cells are disjoint.
"""

from mhb.figlib import FULL, figure


def g(x):
    return 0.9 + 0.5 * (x - 2.4) ** 2


def f1(x):
    return 0.3 + (x - 5) ** 2 / 6


def f2(x):
    return 2.4 - (x - 5.6) ** 2 / 5


assert all(f1(4 + 0.02 * k) < f2(4 + 0.02 * k) for k in range(101))
POINT, SEG, GRAPH, BAND = (0, 1.3), (0.8, 0.6, 2.2), (1.4, 3.4), (4.0, 6.0)
assert POINT[0] < SEG[0] < GRAPH[0] < GRAPH[1] < BAND[0]

ALT = ("Four sets above a horizontal axis, from left to right: a full dot, marked 0; a vertical segment with empty "
       "circles at its ends, marked 1; a curve over an interval with empty circles at its ends, marked 1; and a "
       "shaded region between two dashed curves over an interval, marked 2.")


@figure("f8-omin-cells", size=(FULL * 0.72, 2.1), aspect="auto", alt=ALT)
def cells(c):
    c.arrow((-0.6, 0), (6.6, 0), color="ink", width=0.5)
    c.label((6.6, 0), "x", pos="right", size="footnotesize", gap=3)
    c.point(POINT, r=2.6, color="accent")
    x, a, b = SEG
    c.segment((x, a), (x, b), color="accent", width=1.6)
    for y in (a, b):
        c.point((x, y), r=2.2, hollow=True, color="accent")
    c.function(g, *GRAPH, n=60, color="accent", width=1.6)
    for x in GRAPH:
        c.point((x, g(x)), r=2.2, hollow=True, color="accent")
    xs = [BAND[0] + 2 * k / 50 for k in range(51)]
    c.region([(x, f1(x)) for x in xs] + [(x, f2(x)) for x in reversed(xs)], "accent", 0.8)
    for f in (f1, f2):
        c.function(f, *BAND, n=50, color="accent", width=0.7, dash="dashed")
    for x in BAND:
        c.segment((x, f1(x)), (x, f2(x)), color="accent", width=0.7, dash="dashed")
    for x, t in ((0, "0"), (0.8, "1"), (2.4, "1"), (5.0, "2")):
        c.label((x, 2.85), t, pos="center", size="small")
    for x in (*GRAPH, *BAND, 0, 0.8):
        c.tick((x, 0))
    c.label((-0.62, 2.85), r"\dim", pos="center", size="small")
