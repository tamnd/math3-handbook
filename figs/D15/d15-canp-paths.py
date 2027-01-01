"""D15, Chapter 11, fig:canp-paths. Four canonical paths through one transition t = (z, z').

A schematic picture of def:canp-congestion. The four pairs (x_i, y_i) are different, each path runs from x_i to z,
takes the transition from z to z', and runs on to y_i. The program checks that the pairs are different and that
each path visits z and z' once, in this order, so that it uses t exactly once.
"""

from mhb.figlib import FULL, figure, style

Z, Z2 = (3.0, 1.2), (4.2, 1.2)
XS = [(0.0, 2.4), (0.3, 1.6), (0.3, 0.8), (0.0, 0.0)]
YS = [(7.2, 2.4), (6.9, 1.6), (6.9, 0.8), (7.2, 0.0)]
COL = ["series1", "series2", "series3", "series4"]


def path(i):
    x, y = XS[i], YS[i]
    a = ((x[0] + Z[0]) / 2, (x[1] + Z[1]) / 2 + (0.25 if i < 2 else -0.25))
    b = ((Z2[0] + y[0]) / 2, (Z2[1] + y[1]) / 2 + (0.25 if i < 2 else -0.25))
    return [x, a, Z, Z2, b, y]


PATHS = [path(i) for i in range(4)]
assert len({(p[0], p[-1]) for p in PATHS}) == 4
assert all(p.count(Z) == 1 and p.count(Z2) == 1 and p.index(Z2) == p.index(Z) + 1 for p in PATHS)

ALT = ("Four coloured paths. They start at four points on the left, labelled x_1 to x_4 from top to bottom, and "
       "come together at a point z in the middle. From z a short thick black arrow, labelled t, leads to the point "
       "z' on its right. From z' the four paths spread out again to four points on the right, labelled y_1 to "
       "y_4 from top to bottom.")


@figure("d15-canp-paths", size=(0.9 * FULL, 2.2), alt=ALT)
def draw(c):
    for i, p in enumerate(PATHS):
        c.curve(p[:3], color=COL[i], width=style.CTRL)
        c.curve(p[3:], color=COL[i], width=style.CTRL)
        c.point(p[0], r=2.0, color=COL[i])
        c.point(p[-1], r=2.0, color=COL[i])
        c.label(p[0], f"x_{i + 1}", pos="left", size="footnotesize", gap=4.0)
        c.label(p[-1], f"y_{i + 1}", pos="right", size="footnotesize", gap=4.0)
    c.arrow(Z, Z2, width=style.CURVE)
    c.point(Z, r=2.2)
    c.point(Z2, r=2.2)
    c.label(Z, "z", pos="below", size="footnotesize", gap=6.0)
    c.label(Z2, "z'", pos="below", size="footnotesize", gap=6.0)
    c.label(((Z[0] + Z2[0]) / 2, Z[1]), "t", pos="above", size="footnotesize", gap=5.0)
