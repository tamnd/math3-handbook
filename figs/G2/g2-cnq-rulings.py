"""G2, Chapter 6, fig:cnq-rulings. The two families of lines on the hyperboloid x^2 + y^2 - z^2 = 1 and on z = xy.

Through the point (cos(phi), sin(phi), 0) of the waist circle pass the lines (cos(phi) - t sin(phi),
sin(phi) + t cos(phi), +-t): on them x^2 + y^2 = 1 + t^2 = 1 + z^2. On the saddle z = xy the lines x = lambda, z = lambda y
and y = mu, z = mu x lie on the surface. A line that meets a quadric in three points lies on it,
so the program checks the two ends and the midpoint of each segment.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

TM = 1.25
PHIS = np.linspace(0, 2 * np.pi, 17)[:-1]


def hyp_line(phi, sign):
    p = np.array([np.cos(phi), np.sin(phi), 0.0])
    v = np.array([-np.sin(phi), np.cos(phi), sign])
    return p - TM * v, p + TM * v


def hyp(p):
    return p[0] ** 2 + p[1] ** 2 - p[2] ** 2 - 1


SAD = np.linspace(-1, 1, 9)


def sad(p):
    return p[0] * p[1] - p[2]


for phi in PHIS:
    for sign in (1, -1):
        a, b = hyp_line(phi, sign)
        assert all(abs(hyp(p)) < 1e-12 for p in (a, b, (a + b) / 2))
for c in SAD:
    for a, b in (((c, -1, -c), (c, 1, c)), ((-1, c, -c), (1, c, c))):
        a, b = np.array(a, float), np.array(b, float)
        assert all(abs(sad(p)) < 1e-12 for p in (a, b, (a + b) / 2))

ALT = ("Left: a hyperboloid of one sheet, a tube with a narrow waist, covered by two families of straight lines that "
       "slope in opposite directions; each drawn line of one family crosses nine of the sixteen drawn lines of the "
       "other. Right: a saddle surface covered by a grid of straight lines in two families.")


@figure("g2-cnq-rulings", size=(FULL, 2.5), panels=2, view=(10, 25), alt=ALT)
def rulings(a, b):
    for phi in PHIS:
        for sign, col in ((1, "series1"), (-1, "series2")):
            p, q = hyp_line(phi, sign)
            a.segment3(p, q, color=col, width=style.VECTOR)
    t = np.linspace(0, 2 * np.pi, 73)
    for z in (-TM, 0, TM):
        r = np.sqrt(1 + z * z)
        ring = [(r * np.cos(s), r * np.sin(s), z) for s in t]
        for p, q in zip(ring, ring[1:]):
            a.segment3(p, q, color="muted", width=style.CONSTR)
    a.caption = r"$x^2+y^2-z^2=1$"
    for c in SAD:
        b.segment3((c, -1, -c), (c, 1, c), color="series1", width=style.VECTOR)
        b.segment3((-1, c, -c), (1, c, c), color="series2", width=style.VECTOR)
    b.caption = r"$z=xy$"
