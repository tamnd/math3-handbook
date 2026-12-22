"""A10, Chapter 5, fig:exto-homogenize. The points 1 and 2 on the line t = 1, and the cone over them.

The program checks that (x - t)(x - 2t) is 0 on both lines, is (x - 1)(x - 2) for t = 1 and is x^2 for t = 0.
"""

from mhb.figlib import FULL, figure


def f(x, t):
    return x * x - 3 * x * t + 2 * t * t


for v in range(-5, 6):
    assert f(v, v) == f(2 * v, v) == 0 and f(v, 1) == (v - 1) * (v - 2) and f(v, 0) == v * v

ALT = ("The plane with the horizontal coordinate x and the vertical coordinate t. Two colored lines go through the "
       "origin. They meet the horizontal line t = 1 at the points x = 1 and x = 2. At the origin a ring marks the "
       "double point on the line t = 0.")


@figure("a10-exto-homogenize", size=(FULL, 2.4), alt=ALT)
def homogenize(c):
    for m in (1, 2):
        c.segment((-0.45 * m, -0.45), (1.5 * m, 1.5), color="accent", width=1.2)
        c.label((1.5 * m, 1.5), "x = t" if m == 1 else "x = 2t", pos="above", color="accent")
    c.segment((-1.6, 1), (3.7, 1), width=0.9)
    c.segment((-1.6, 0), (3.7, 0), width=0.9)
    c.label((-1.6, 1), "t = 1", pos="left")
    c.label((-1.6, 0), "t = 0", pos="left")
    c.label((3.7, 1), "N", pos="right")
    c.label((3.7, 0), "k[x]/(x^2)", pos="right")
    for m in (1, 2):
        assert f(m, 1) == 0
        c.point((m, 1), str(m), pos="below right")
    c.point((0, 0))
    c.point((0, 0), hollow=True, r=4.0)
    c.point((0, 0))
