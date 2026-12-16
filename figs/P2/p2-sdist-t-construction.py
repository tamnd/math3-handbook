"""P2, Chapter 2, fig:sdist-t-construction (06-sdist-t.md). The t ratio as a slope.

The method: with the seed 1, 2000 draws of V ~ chi^2(4), then 2000 draws of Z ~ N(0, 1); W = sqrt(V/4). The point
(W, Z) is drawn in the accent when |Z/W| > 2.776 = t_{4,0.025}. The program checks that 4.4 percent of the points
lie outside the band and that the points fit the window.
"""

import numpy as np

from mhb.figlib import FULL, figure

RNG = np.random.default_rng(1)
V = RNG.chisquare(4, 2000)
Z = RNG.normal(size=2000)
W = np.sqrt(V / 4)
T = 2.776
OUT = np.abs(Z) > T * W
assert round(100 * OUT.mean(), 1) == 4.4
assert W.max() < 2.6 and np.abs(Z).max() < 4

ALT = ("A cloud of 2000 points with W from 0 to 2.6 across and Z from -4 to 4 up, and two lines from the origin with "
       "the slopes 2.776 and -2.776. Almost all points lie between the lines. The few outside are near the vertical "
       "axis, where W is small, and are highlighted.")


@figure("p2-sdist-t-construction", size=(FULL, 2.4), aspect="auto", alt=ALT)
def construction(c):
    c.axes(0, 2.6, -4, 4, xlabel="w", ylabel="z", xticks=[0.5, 1, 1.5, 2, 2.5], yticks=[-4, -2, 2, 4],
           origin=(0, 0))
    c.view(0, 2.6, -4, 4)
    for w, z, o in zip(W, Z, OUT):
        c.point((w, z), color="series2" if o else "series1", r=0.9 if o else 0.5)
    c.line((0, 0), (1, T), color="ink", width=0.8)
    c.line((0, 0), (1, -T), color="ink", width=0.8)
    c.label((1.4, T * 1.4), r"z = 2.776\,w", pos="left", size="footnotesize")
    c.label((1.4, -T * 1.4), r"z = -2.776\,w", pos="left", size="footnotesize")
