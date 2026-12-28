"""G14, Chapter 13, fig:chrn-diagonal. Two sets of points V and W on a line X, and V x W with the diagonal in X x X."""

from mhb.figlib import FULL, figure

V, W = [1.0, 2.2, 4.4], [2.2, 3.4, 4.4]
COMMON = [v for v in V for w in W if v == w]
assert COMMON == [2.2, 4.4] and len(V) * len(W) == 9

ALT = ("A square stands for X times X, with the diagonal from the lower left corner to the upper right corner. Three points V lie "
       "on the line X below and three points W on the line X at the left. Of the nine points of V times W two lie on the diagonal.")


@figure("g14-chrn-diagonal", size=(FULL, 2.6), alt=ALT)
def diagonal(c):
    s = 5.4
    c.polygon([(0, 0), (s, 0), (s, s), (0, s)], color="muted", width=0.7)
    for v in V:
        c.segment((v, 0), (v, s), color="light", width=0.6)
    for w in W:
        c.segment((0, w), (s, w), color="light", width=0.6)
    c.segment((0, 0), (s, s), color="series1", width=1.4)
    c.label((s, s), r"\delta(X)", pos="right", color="series1")
    for v in V:
        for w in W:
            c.point((v, w), color="series2" if v == w else "ink", r=2.8 if v == w else 1.8)
    c.segment((0, -1.0), (s, -1.0), color="ink", width=1.2)
    c.segment((-1.0, 0), (-1.0, s), color="ink", width=1.2)
    for v in V:
        c.point((v, -1.0), color="series2" if v in COMMON else "ink", r=2.2)
    for w in W:
        c.point((-1.0, w), color="series2" if w in COMMON else "ink", r=2.2)
    c.label((s, -1.0), r"X \supset V", pos="right")
    c.label((-1.0, s), r"X \supset W", pos="above")
