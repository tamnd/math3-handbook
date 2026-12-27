"""G16, Chapter 9, fig:jhol-monotone. The area of the curve w = z^2 in a ball of radius s, divided by pi s^2.

The program asserts that the formula 2 - tau/s^2 agrees with the integral of the area element 1 + 4|z|^2 over the disc
|z|^2 < tau, that this disc is the part in the ball, and that the quotient grows from 1 to 2.
"""

import math

import numpy as np

from mhb.figlib import figure, style

tau = lambda s: (np.sqrt(1 + 4 * s * s) - 1) / 2
quotient = lambda s: 2 - tau(s) / (s * s)
g, c = np.polynomial.legendre.leggauss(20)
for s in (0.1, 0.5, 1.0, 2.0, 4.0):
    R = math.sqrt(tau(s))
    assert math.isclose(R**2 + R**4, s * s)
    r = R * (g + 1) / 2
    area = float(np.sum(c * R / 2 * 2 * math.pi * r * (1 + 4 * r * r)))
    assert math.isclose(area / (math.pi * s * s), quotient(s), rel_tol=1e-12)
grid = np.linspace(0.02, 40, 4000)
assert np.all(np.diff(quotient(grid)) > 0) and abs(quotient(0.02) - 1) < 1e-3 and 1.97 < quotient(40.0) < 2

RADII, COL = (0.5, 1.0, 2.0), ("series1", "series2", "series3")
ALT = ("Two panels. On the left three circles around the origin and a black parabola that opens upward from the origin "
       "and leaves the largest circle. On the right a black curve that starts at the height 1 and rises toward the "
       "height 2, between two dashed lines at these heights. Three dots on it have the colors of the circles.")


@figure("g16-jhol-monotone", size=(5.0, 2.35), panels=2, share=False, ratios=(1, 1.3), alt=ALT)
def draw(a, b):
    a.axes(-2.1, 2.1, -2.1, 2.1, xlabel="z", ylabel="w", xticks=(), yticks=(), zero="", over=0.3)
    x = np.linspace(-1.5, 1.5, 81)
    a.path(np.stack([x, x * x], axis=-1), color="ink", width=1.3)
    for r, col in zip(RADII, COL):
        a.circle((0, 0), r, color=col, width=1.1)
    a.view(-2.3, 2.5, -2.2, 2.75)
    a.caption = "the curve and three balls"
    s = np.linspace(0.01, 4, 160)
    b.axes(0, 4, 0, 2, xlabel="s", ylabel=r"a(s)/(\pi s^2)", xticks=(1, 2, 3, 4), yticks=(1, 2), zero="0", over=0.3)
    for h in (1, 2):
        b.path([(0, h), (4.1, h)], color="muted", width=0.6, dash="dashed")
    b.path(np.stack([s, quotient(s)], axis=-1), color="ink", width=1.3)
    for r, col in zip(RADII, COL):
        b.point((r, float(quotient(r))), color=col, r=2.4)
    b.view(-0.45, 4.6, -0.4, 2.85)
    b.caption = "the quotient"
