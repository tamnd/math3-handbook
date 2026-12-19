"""C1, Chapter 12, fig:stf-implicit-regions. The regions of absolute stability of four implicit Runge-Kutta methods:
implicit Euler, the trapezoidal rule, the two-stage Gauss method (order 4) and the two-stage Radau IIA method (order
3). Each contains the left half plane, so each method is A-stable. The program checks |R(iy)| = 1 for the trapezoidal
rule and Gauss (to 1e-12), |R| < 1 at 400 random points of the left half plane for all four, the white disc
|z - 1| < 1 of implicit Euler, and the poles 2 +- i sqrt 2 of the Radau method, which lie in its white set."""

import math

import numpy as np

from _stf import GAUSS2, IMPLICIT_EULER, RADAU2, TRAPEZOID, draw_boundary, fill_outside, grid, stab
from mhb.figlib import FULL, figure

METHODS = [("implicit Euler", IMPLICIT_EULER), ("trapezoidal rule", TRAPEZOID), ("Gauss, 2 stages", GAUSS2),
           ("Radau IIA, 2 stages", RADAU2)]
W = (-3.0, 7.0, -5.0, 5.0)
XS, YS, Z = grid(*W, 400, 400)
y = np.linspace(-50, 50, 1001)
for _, t in METHODS[1:3]:
    assert np.abs(np.abs(stab(t, 1j * y)) - 1).max() < 1e-12
rng = np.random.default_rng(12)
zl = -rng.exponential(3, 400) + 1j * rng.normal(0, 5, 400)
for _, t in METHODS:
    assert np.abs(stab(t, zl)).max() < 1
G0 = np.abs(stab(IMPLICIT_EULER, Z)) - 1
assert ((G0 > 0) == (np.abs(Z - 1) < 1)).mean() > 0.999
G3 = np.abs(stab(RADAU2, Z)) - 1
P = 2 + 1j * math.sqrt(2)
assert abs(XS[(G3 > 0).any(axis=0)].max() - 6) < 0.05
assert abs(1 - 2 * P / 3 + P * P / 6) < 1e-12 and abs(stab(RADAU2, np.array([P * (1 + 1e-9)]))[0]) > 1e6

ALT = ("Four panels of the complex plane, each from -3 to 7 across. Implicit Euler: everything is shaded except the "
       "disc of radius 1 about 1. The trapezoidal rule and the two-stage Gauss method: the left half plane is shaded "
       "and the right half plane is white, with the boundary on the imaginary axis. The two-stage Radau IIA method: "
       "everything is shaded except a white oval in the right half plane that touches 0, reaches 6 on the real "
       "axis and 3.9 up, with the two poles 2 plus or minus i root 2 marked inside it.")


@figure("c1-stf-implicit-regions", size=(FULL, 1.75), panels=4, cols=4, aspect="equal", alt=ALT)
def plot(*cs):
    x0, x1, y0, y1 = W
    for i, (c, (name, _)) in enumerate(zip(cs, METHODS)):
        c.axes(x0, x1, y0, y1, xlabel="", ylabel="", xticks=[-2, 2, 4, 6], yticks=[-4, -2, 2, 4], grid=False,
               over=0.2, zero="")
        # The boundary runs through the tick labels 2 in (a), and 2 and 6 in (d).
        for it in c.items:
            if it["kind"] == "label" and it["pos"] == "below" and it["text"] in {0: ("$2$",), 3: ("$2$", "$6$")}.get(i, ()):
                it["halo"] = True
        if i in (1, 2):
            c.region([(x0, y0), (0, y0), (0, y1), (x0, y1)], color="accent", k=0.85)
            c.path([(0, y0), (0, y1)], color="accent", width=0.9)
        else:
            G = G0 if i == 0 else G3
            fill_outside(c, XS, YS, G, color="accent", k=0.85)
            draw_boundary(c, XS, YS, G, color="accent", width=0.9)
        c.path([(x0, 0), (x1, 0)], color="ink", width=0.4)
        c.path([(0, y0), (0, y1)], color="ink", width=0.4)
        if i == 3:
            for s in (1, -1):
                c.point((P.real, s * P.imag), r=1.2)
        c.caption = name
