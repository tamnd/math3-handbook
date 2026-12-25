"""G2, Chapter 10, fig:hyb-lines. A line of the hyperboloid model.

The plane through 0 with the Lorentz normal m = (cosh 0.6, 0, sinh 0.6) is the plane x1 = tanh(0.6) x3. It meets the
sheet in the line through p = (sinh 0.6, 0, cosh 0.6) in the direction u = (0, 1, 0). The program checks that m is a
unit spacelike vector, that <p, m> = <u, m> = 0, and that the drawn curve lies on the sheet and in the plane.
"""

import numpy as np

from mhb.figlib import figure


def form(x, y):
    return x[0] * y[0] + x[1] * y[1] - x[2] * y[2]


D = 0.6
M = np.array([np.cosh(D), 0, np.sinh(D)])
P = np.array([np.sinh(D), 0, np.cosh(D)])
U = np.array([0.0, 1.0, 0.0])
assert abs(form(M, M) - 1) < 1e-12 and abs(form(P, M)) < 1e-12 and form(U, M) == 0
LINE = [np.cosh(t) * P + np.sinh(t) * U for t in np.linspace(-1.2, 1.2, 81)]
for g in LINE:
    assert abs(form(g, g) + 1) < 1e-12 and abs(form(g, M)) < 1e-12
RMAX = 1.45


def point(r, phi):
    return np.array([np.sinh(r) * np.cos(phi), np.sinh(r) * np.sin(phi), np.cosh(r)])


ALT = ("The upper sheet of the hyperboloid, drawn with circles and climbing lines. A tilted plane through the "
       "origin, shaded, cuts the sheet in a curve drawn in colour: a hyperbolic line. An arrow from the origin marks "
       "the normal vector m. It points outside the light cone, upward at about 28 degrees to the horizontal.")


@figure("g2-hyb-lines", size=(3.6, 2.9), view=(-62, 12), alt=ALT)
def lines(c):
    phis = np.linspace(0, 2 * np.pi, 145)
    for r in np.linspace(0.3, RMAX, 5):
        c.curve([point(r, t) for t in phis], color="muted", width=0.4)
    for k in range(16):
        t = 2 * np.pi * k / 16
        c.curve([point(r, t) for r in np.linspace(0, RMAX, 40)], color="muted", width=0.4)
    h = 2.3
    dirp = P / P[2]
    c.polygon3([-1.7 * U, 1.7 * U, h * dirp + 1.7 * U, h * dirp - 1.7 * U], fill="accent", k=0.25, opacity=0.5)
    c.curve(LINE, color="accent", width=1.4)
    c.arrow3((0, 0, 0), M, color="ink", label=r"m", pos="below")
    c.point(P, r"p", pos="right", halo=True)
    c.point((0, 0, 0), "0", pos="below left")
