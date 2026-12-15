"""N2, Chapter 9, fig:lag-disc.

The function f(x, y) = x^2 + 2y^2 - x on the closed unit disc. Its level curves (x - 1/2)^2 + 2y^2 = c + 1/4 are
ellipses around the critical point (1/2, 0), where f = -1/4 is the smallest value. The level curve f = 9/4 touches the
circle at (-1/2, +-sqrt 3/2), where f is largest on the disc. The level curve f = 0 touches the circle from inside at
(1, 0); there the multiplier is 1/2 > 0 and f grows outward, so (1, 0) is no minimum on the disc.

The method: the program checks the level curves, the values of f at the special points, the multipliers 2 and 1/2,
and the largest and smallest values of f on a grid of 401 x 401 points of the disc.
"""

import math

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return x * x + 2 * y * y - x


def level(cv):
    r2 = cv + 0.25
    s = np.linspace(0, 2 * math.pi, 181)
    pts = [(0.5 + math.sqrt(r2) * math.cos(t), math.sqrt(r2 / 2) * math.sin(t)) for t in s]
    assert all(abs(f(x, y) - cv) < 1e-12 for x, y in pts)
    return [p for p in pts if p[0] ** 2 + p[1] ** 2 <= 1.6 ** 2]


TOP = (-0.5, math.sqrt(3) / 2)
assert abs(f(*TOP) - 2.25) < 1e-12 and f(0.5, 0) == -0.25 and f(1, 0) == 0
for p, lam in [(TOP, 2.0), ((1.0, 0.0), 0.5)]:
    x, y = p
    assert np.allclose([2 * x - 1, 4 * y], [lam * 2 * x, lam * 2 * y])
g = np.linspace(-1, 1, 401)
X, Y = np.meshgrid(g, g)
F = np.where(X ** 2 + Y ** 2 <= 1, f(X, Y), np.nan)
assert abs(np.nanmax(F) - 2.25) < 1e-2 and abs(np.nanmin(F) + 0.25) < 1e-9
ALT = ("The unit circle with the shaded disc inside it. Nested ellipses around the point (1/2, 0) are level curves "
       "of f. The ellipse f = 0 touches the circle from inside at (1, 0). The ellipse f = 9/4 is larger and touches "
       "the circle at two points (-1/2, 0.87) and (-1/2, -0.87), which are marked, where f is largest.")


@figure("n2-lagrange-disc", size=(2.7, 2.3), alt=ALT)
def disc(c):
    c.view(-1.5, 2.0, -1.3, 1.3)
    c.circle((0, 0), 1.0, color="ink", width=1.2, fill="accent!10")
    for cv in (0.0, 1.0):
        c.path(level(cv), color="muted", width=0.7, dash="dashed")
    c.path(level(2.25), color="accent", width=0.9)
    c.point((0.5, 0), r"(\tfrac12, 0)", pos="below", size="small")
    c.point((1, 0), color="ink", hollow=True)
    c.point(TOP, color="accent")
    c.point((TOP[0], -TOP[1]), color="accent")
    c.label((1, 0), "f = 0", pos="right", size="small", color="muted")
    c.label((1.3, 0.93), r"f = \tfrac94", pos="right", size="small", color="accent")
