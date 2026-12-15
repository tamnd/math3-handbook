"""N2, Chapter 10, fig:mult-region-type-2.

A region D between two graphs over the y-axis: the points (x, y) with 0 <= y <= 2 and p(y) <= x <= q(y), where
p(y) = 0.3 + 0.2y^2 and q(y) = 2 - 0.3(y - 1)^2. The horizontal segment at y = 1.3 runs from p(1.3) = 0.638 to
q(1.3) = 1.973.

The method: the program checks that p < q on [0, 2].
"""

import numpy as np

from mhb.figlib import figure


def p(y):
    return 0.3 + 0.2 * y * y


def q(y):
    return 2 - 0.3 * (y - 1) ** 2


C, D, Y0 = 0.0, 2.0, 1.3
assert all(p(y) < q(y) for y in np.linspace(C, D, 1001))
YS = np.linspace(C, D, 80)
ALT = ("A shaded region in the plane between the horizontal lines y = c and y = d, bounded on the left by the curve "
       "x = p(y) and on the right by the curve x = q(y). A horizontal segment at one y crosses the region from the "
       "left curve to the right curve.")


@figure("n2-region-type-2", size=(2.6, 2.3), alt=ALT)
def region(c):
    c.axes(0, 2.4, 0, 2.2, xticks=(), yticks=[0.0001, Y0, D], yticklabels=["c", "y", "d"], zero="")
    pts = [(p(y), y) for y in YS] + [(q(y), y) for y in YS[::-1]]
    c.region(pts, color="accent", k=0.85)
    c.path([(p(y), y) for y in YS], color="ink", width=0.9)
    c.path([(q(y), y) for y in YS], color="ink", width=0.9)
    c.segment((p(D), D), (q(D), D), color="ink", width=0.6)
    c.segment((p(Y0), Y0), (q(Y0), Y0), color="accent", width=1.0)
    c.point((p(Y0), Y0), color="accent")
    c.point((q(Y0), Y0), color="accent")
    c.label((p(1.55), 1.55), "x = p(y)", pos="left", size="small")
    c.label((q(0.4), 0.4), "x = q(y)", pos="right", size="small")
    c.label((1.2, 0.7), "D", pos="center", size="small")
