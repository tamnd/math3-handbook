"""F7, Chapter 11, fig:idty-transport. Transport of a point of a fibre along a path in the base.

The base A is a band at the bottom, and p is a curve in it from x to y. The family P stands over the base, with a
vertical fibre over each point. The lift of p starts at the point u of the fibre P x and moves over p: at each
sample its first coordinate is that of p, and its height changes with the sample. The program checks that the lift
lies over p sample by sample, and that it starts in the fibre over x and ends in the fibre over y.
"""

import numpy as np

from f7idty import bezier, mid_arrow
from mhb.figlib import FULL, figure

H = 2.1
BASE = (0.2, 0.75)             # the lower and upper edge of the band of the base
FIB = (1.0, 1.9)               # the lower and upper end of each fibre
X, Y = (1.3, 0.45), (3.9, 0.5)
p = bezier(X, (2.2, 0.75), (3.0, 0.2), Y)
U = 1.25
lift = np.stack([p[:, 0], U + 0.4 * np.sin(np.linspace(0, np.pi, len(p))) + 0.1 * np.linspace(0, 1, len(p))],
                axis=1)
assert np.allclose(lift[:, 0], p[:, 0])
assert np.isclose(lift[0, 0], X[0]) and np.isclose(lift[-1, 0], Y[0])
assert all(FIB[0] < h < FIB[1] for h in lift[:, 1])
ALT = ("At the bottom a grey band, the base type A, with a curved path p from a point x to a point y. Above the "
       "band stands the family P: thin vertical fibres, with the fibre P x over x and the fibre P y over y drawn "
       "darker. A curve, the lift of p, runs from the point u of P x over the path p to the point transport of p "
       "and u in P y.")


@figure("f7-idty-transport", size=(FULL, H), alt=ALT)
def transport(c):
    c.view(0, FULL, 0, H)
    x0, x1 = 0.6, FULL - 0.6
    c.region([(x0, BASE[0]), (x1, BASE[0]), (x1, BASE[1]), (x0, BASE[1])], color="muted", k=0.75)
    c.region([(x0, FIB[0]), (x1, FIB[0]), (x1, FIB[1]), (x0, FIB[1])], color="muted", k=0.88)
    for fx in np.linspace(x0 + 0.15, x1 - 0.15, 12):
        if min(abs(fx - X[0]), abs(fx - Y[0])) < 0.2:
            continue
        c.segment((fx, FIB[0]), (fx, FIB[1]), color="muted", width=0.3)
    for (fx, _), name in ((X, r"P\,x"), (Y, r"P\,y")):
        c.segment((fx, FIB[0]), (fx, FIB[1]), color="ink", width=0.8)
        c.label((fx, FIB[1]), name, pos="above")
        c.segment((fx, BASE[1] + 0.05), (fx, FIB[0] - 0.05), color="muted", width=0.4, dash="dotted")
    c.curve(p, color="series1", width=0.9)
    mid_arrow(c, p, color="series1")
    c.label(p[len(p) // 2], "p", pos="above", color="series1", size="footnotesize")
    c.point(X, "x", pos="left")
    c.point(Y, "y", pos="right")
    c.curve(lift, color="series2", width=0.9)
    mid_arrow(c, lift, color="series2")
    c.point(lift[0], "u", pos="left", color="series2")
    c.point(lift[-1], color="series2")
    c.label(lift[-1], r"\mathrm{transport}^P(p, u)", pos="right", color="series2", halo=True)
    c.label((x1, BASE[0] + 0.05), "A", pos="above left")
    c.label((x1, FIB[0] + 0.05), "P", pos="above left")
