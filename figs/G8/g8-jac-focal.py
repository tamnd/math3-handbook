"""G8, Chapter 5, fig:jac-focal.

The ellipse (a cos t, b sin t) with a = 2, b = 1.4, and 72 of its normals from the curve to the centre of curvature, the
point c + nu/kappa with the inner unit normal nu. These points form the evolute ((a^2 - b^2) cos^3 t/a, -(a^2 - b^2) sin^3 t/b), the thick curve. Its four
cusps are (+-1.02, 0) and (0, +-1.457), and the last two lie outside of the ellipse.

The program computes kappa = ab/(a^2 sin^2 t + b^2 cos^2 t)^(3/2), checks the formula of the evolute, and checks that 1 - r kappa = 0 at the end of
each normal is the first zero of the length of the Jacobi field, which it finds by differences.
"""

import math

import numpy as np

from mhb.figlib import figure

A, B = 2.0, 1.4


def curve(t):
    return np.array([A * math.cos(t), B * math.sin(t)])


def inner(t):
    n = np.array([-B * math.cos(t), -A * math.sin(t)])
    return n / np.linalg.norm(n)


def kappa(t):
    return A * B / (A * A * math.sin(t) ** 2 + B * B * math.cos(t) ** 2) ** 1.5


def evolute(t):
    return np.array([(A * A - B * B) * math.cos(t) ** 3 / A, -(A * A - B * B) * math.sin(t) ** 3 / B])


for t in np.linspace(0, 6, 25):
    k, h = kappa(t), 1e-6
    assert np.linalg.norm(curve(t) + inner(t) / k - evolute(t)) < 1e-12
    for r in (0.0, 0.5 / k, 1 / k):
        f = lambda u: curve(u) + r * inner(u)
        J = (f(t + h) - f(t - h)) / (2 * h)
        speed = np.linalg.norm(curve(t + h) - curve(t - h)) / (2 * h)
        assert abs(np.linalg.norm(J) - speed * (1 - r * k)) < 1e-6
assert abs(evolute(0)[0] - 1.02) < 1e-12 and abs(evolute(math.pi / 2)[1] + 1.457) < 5e-4
ALT = ("An ellipse with many segments that start on it and go inside, orthogonal to it. They end on a thick curve with four tips, like a "
       "star with curved sides, whose top and bottom tips lie a little outside of the ellipse.")


@figure("g8-jac-focal", size=(3.6, 2.6), alt=ALT)
def picture(ax):
    for i in range(72):
        t = 2 * math.pi * i / 72
        ax.path([curve(t), evolute(t)], color="accent", width=0.4)
    ts = np.linspace(0, 2 * math.pi, 145)[:-1]
    ax.path([curve(t) for t in ts], color="ink", width=1.2, closed=True)
    ax.path([evolute(t) for t in np.linspace(0, 2 * math.pi, 145)], color="ink", width=1.8)
