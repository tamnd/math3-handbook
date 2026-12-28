"""G14, Chapter 7, fig:rrsf-tacnode. The tacnode v^2 = u^4 and its two blow-ups.

With v = su the strict transform is s^2 = u^2, and E_1 is u = 0. With u = ws it is w^2 = 1, E_2 is s = 0, and E_1 is w = 0.
"""

import numpy as np

from mhb.figlib import FULL, figure

U = np.linspace(-1.2, 1.2, 61)
for sign, W in ((1, 1), (-1, -1)):
    v = sign * U ** 2
    s = sign * U
    assert np.allclose(v ** 2, U ** 4) and np.allclose(v, s * U) and np.allclose(W * s, U)
ON_E2 = {"E_1": 0, "C+": 1, "C-": -1}                                # the values of w on s = 0
assert len(set(ON_E2.values())) == 3
S = 4.6

ALT = ("Three pictures from left to right, with arrows to the right. Left: a horizontal line E_2 is met by three vertical "
       "lines, the two branches and E_1 between them. Middle: the two branches cross each other and the vertical line E_1 "
       "in one point. Right: two parabolas touch each other in the point x.")


@figure("g14-rrsf-tacnode", size=(FULL, 2.2), alt=ALT)
def tacnode(c):
    c.segment((-1.55, 0), (1.55, 0), color="series3", width=1.5)
    c.label((1.6, 0), "E_2", pos="right", size="small", color="series3")
    c.segment((0, -1.35), (0, 1.35), color="series4", width=1.5)
    c.label((0, 1.4), "E_1", pos="above", size="small", color="series4")
    for w, col in ((1, "series1"), (-1, "series2")):
        c.segment((w, -1.2), (w, 1.2), color=col, width=1.4)
        c.point((w, 0), color=col, r=2.6)
        c.polyline([(S + 0.95 * u, 0.95 * w * u) for u in U], color=col, width=1.4)
        c.polyline([(2 * S + u, w * u * u * 0.9) for u in U], color=col, width=1.4)
    c.point((0, 0), color="series4", r=2.6)
    c.segment((S, -1.35), (S, 1.35), color="series4", width=1.5)
    c.label((S, 1.4), "E_1", pos="above", size="small", color="series4")
    c.point((S, 0), color="ink", r=2.6)
    c.point((2 * S, 0), color="ink", r=2.6)
    c.label((2 * S, 0.12), "x", pos="above", size="small")
    c.arrow((2.35, 0), (3.2, 0), width=0.9)
    c.arrow((S + 1.45, 0), (2 * S - 1.5, 0), width=0.9)
