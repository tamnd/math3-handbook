"""N4, Chapter 6, fig:frob-indicial. The indicial polynomial F(r) = r^2 - nu^2 for nu = 1/3, 0 and 1.

For each nu the program marks the points r_2 + k, k = 0, 1, 2, 3, with r_2 = -nu, and checks the three cases of the
text in exact rational arithmetic: for nu = 1/3 the values F(r_2 + k), k >= 1, are not 0; for nu = 0 the roots
coincide; for nu = 1 the value F(r_2 + 2) is 0 and F(r_2 + 1), F(r_2 + 3) are not.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure, style

NUS = [Fr(1, 3), Fr(0), Fr(1)]


def F(r, nu):
    return r * r - nu * nu


assert all(F(-NUS[0] + k, NUS[0]) != 0 for k in range(1, 20))
assert F(NUS[1], NUS[1]) == 0 and NUS[1] == -NUS[1]
assert F(-NUS[2] + 2, NUS[2]) == 0 and F(-NUS[2] + 1, NUS[2]) != 0 and F(-NUS[2] + 3, NUS[2]) != 0

ALT = ("Three panels, each with an upward parabola over r from minus 1.5 to 3 and dots on the r axis at the lower "
       "root and at the next three points one unit apart. Left: the roots are minus and plus one third, and no dot "
       "after the first falls on a root. Middle: the parabola touches the axis at 0, a double root. Right: the "
       "roots are minus 1 and 1, and the third dot falls on the root 1.")
H_IN = 1.9
RS = np.linspace(-1.5, 3.0, 181)


def panel(c, nu, cap):
    c.view(-1.8, 3.4, -1.35, 3.3)
    c.axes(-1.6, 3.2, -1.2, 3.1, xlabel="r", ylabel="F", xticks=[-1, 1, 2, 3], yticks=[-1, 1, 2], halo=True)
    nf = float(nu)
    pts = [(float(r), float(r * r - nf * nf)) for r in RS if r * r - nf * nf <= 3.1]
    c.path(pts, color="series1", width=style.CURVE)
    c.point((nf, 0.0), color="series2", hollow=True, r=3.6)
    c.point((-nf, 0.0), color="series2", hollow=True, r=3.6)
    for k in range(4):
        r = -nu + k
        c.point((float(r), 0.0), color="ink", r=1.7)
    c.caption = cap


@figure("n4-frob-indicial", size=(FULL, H_IN), panels=3, aspect="auto", alt=ALT)
def indicial(a, b, d):
    panel(a, NUS[0], r"$\nu = \frac13$")
    panel(b, NUS[1], r"$\nu = 0$")
    panel(d, NUS[2], r"$\nu = 1$")
