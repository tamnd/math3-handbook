"""G11, Chapter 1, fig:clsp-homotopy. The maps f_i of the proof that pullbacks along homotopic maps are isomorphic.

X is the interval [0, 1], and the partition of unity has three functions: phi_1 is 1 on [0, 0.3] and falls to 0 at 0.5, phi_3 rises
from 0 at 0.5 to 1 at 0.8, and phi_2 = 1 - phi_1 - phi_3. The program checks that they are not negative and add up to 1, that the
support of phi_2 is [0.3, 0.8], and it draws the graphs of psi_1 = phi_1, psi_2 = phi_1 + phi_2 and psi_3 = 1 in the square X x I.
The arrows show f_1(x, t) = (x, min(t, psi_1(x))).
"""

import numpy as np

from mhb.figlib import FULL, figure

WX, HT = 4.6, 2.3          # the drawn width of X and height of I


def ramp(x, a, b):
    return np.clip((x - a) / (b - a), 0.0, 1.0)


def phi1(x):
    return 1.0 - ramp(x, 0.3, 0.5)


def phi3(x):
    return ramp(x, 0.5, 0.8)


def phi2(x):
    return 1.0 - phi1(x) - phi3(x)


XS = np.linspace(0, 1, 1001)
P1, P2, P3 = phi1(XS), phi2(XS), phi3(XS)
assert (P1 >= -1e-12).all() and (P2 >= -1e-12).all() and (P3 >= -1e-12).all()
assert np.allclose(P1 + P2 + P3, 1)
sup = XS[P2 > 1e-12]
assert abs(sup.min() - 0.3) < 2e-3 and abs(sup.max() - 0.8) < 2e-3
PSI = [P1, P1 + P2, np.ones_like(XS)]
assert (PSI[0] <= PSI[1] + 1e-12).all() and (PSI[1] <= PSI[2] + 1e-12).all()
KNOTS = [0, 0.3, 0.5, 0.8, 1]                                      # the graphs are polygons with these corners


def at(x, t):
    return (WX * x, HT * t)


ALT = ("A rectangle with a horizontal side X and a vertical side t. A shaded vertical strip covers the middle part where phi 2 is "
       "not zero. Three graphs run across the rectangle: psi 1 is at the top on the left and falls to the bottom at the middle, psi 2 "
       "stays at the top longer and falls to the bottom near the right, and psi 3 is the top side. Short arrows go down from the top "
       "to the graph of psi 1.")


@figure("g11-clsp-homotopy", size=(FULL, 2.4), alt=ALT)
def homotopy(a):
    a.region([at(0.3, 0), at(0.8, 0), at(0.8, 1), at(0.3, 1)], color="series2", k=0.85)
    a.path([at(0, 0), at(1, 0), at(1, 1), at(0, 1)], color="muted", width=0.6, closed=True)
    names = [r"\psi_1", r"\psi_2", r"\psi_3 = 1"]
    for i, col, w in ((2, "series3", 2.2), (1, "series2", 1.6), (0, "series1", 1.1)):     # psi_1 on top
        ys = [float(np.interp(x, XS, PSI[i])) for x in KNOTS]
        a.path([at(x, y) for x, y in zip(KNOTS, ys)], color=col, width=w)
    a.label(at(0.42, 0.45), names[0], pos="left", color="series1", gap=4)
    a.label(at(0.68, 0.45), names[1], pos="right", color="series2", gap=4)
    a.label(at(1.0, 1.0), names[2], pos="right", color="series3", gap=4)
    for x in (0.45, 0.6, 0.75, 0.9):
        y = float(phi1(x))
        if 0.93 - y > 0.12:
            a.arrow(at(x, 0.93), at(x, y + 0.03), color="ink", width=0.6)
    a.label(at(0.9, 0.55), "f_1", pos="right", gap=3)
    a.label(at(0.55, 0), r"\operatorname{supp} \varphi_2", pos="below", gap=4)
    a.label(at(1.0, 0), "X", pos="below right", gap=3)
    a.label(at(0, 0.5), "t", pos="left", gap=4)
    a.label(at(0, 0), "0", pos="below left", gap=2, size="footnotesize")
    a.label(at(0, 1), "1", pos="left", gap=3, size="footnotesize")
