"""G3, Chapter 5, fig:gmap-dupin.

Dupin's indicatrix k1 xi^2 + k2 eta^2 = +-1 (def:gmap-dupin) in the principal coordinates of the tangent plane, for
the four kinds of points of def:gmap-point-types. (a) Elliptic, k1 = 2, k2 = 1: an ellipse. (b) Hyperbolic, k1 = 1,
k2 = -2: two conjugate hyperbolas, with the asymptotic directions as their asymptotes (dashed). (c) Parabolic,
k1 = 1, k2 = 0: two parallel lines. (d) Planar, the monkey saddle z = x^3 - 3xy^2 at 0: the indicatrix is empty, and
the curves x^3 - 3xy^2 = +-1 drawn in grey take its place (fig:gmap-monkey).

The method: the curves are drawn from their parametrizations, (cos t / sqrt(k1), sin t / sqrt(k2)) for the ellipse
and (+-cosh t / sqrt(k1), sinh t / sqrt(-k2)) and its partner for the hyperbolas; for the cubic, the curve
r^3 cos(3 phi) = +-1 in polar coordinates. The program checks that the points satisfy their equations.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

L = 1.6                                      # the half width of each panel
TS = np.linspace(-1.6, 1.6, 121)


def ellipse(k1, k2):
    return [(math.cos(t) / math.sqrt(k1), math.sin(t) / math.sqrt(k2)) for t in np.linspace(0, 2 * math.pi, 145)]


def hyperbolas(k1, k2):
    """The branches of k1 xi^2 + k2 eta^2 = 1 and = -1 for k1 > 0 > k2."""
    a, b = 1 / math.sqrt(k1), 1 / math.sqrt(-k2)
    out = []
    for s in (1, -1):
        out.append([(s * a * math.cosh(t), b * math.sinh(t)) for t in TS])
        out.append([(a * math.sinh(t), s * b * math.cosh(t)) for t in TS])
    return out


def cubic(c):
    """The branches of r^3 cos(3 phi) = c, c = +-1, cut at r = L * 1.4."""
    out = []
    for k in range(3):
        mid = 2 * math.pi * k / 3 + (0 if c > 0 else math.pi / 3)
        ph = mid + np.linspace(-math.pi / 6 + 1e-3, math.pi / 6 - 1e-3, 201)
        r = (abs(c) / np.cos(3 * (ph - mid))) ** (1 / 3)
        keep = r < 1.4 * L
        out.append(list(zip((r * np.cos(ph))[keep], (r * np.sin(ph))[keep])))
    return out


for x, y in ellipse(2, 1):
    assert abs(2 * x * x + y * y - 1) < 1e-12
for i, br in enumerate(hyperbolas(1, -2)):
    for x, y in br:
        assert abs(x * x - 2 * y * y - (1 if i in (0, 2) else -1)) < 1e-9
for c in (1, -1):
    for br in cubic(c):
        for x, y in br:
            assert abs(x ** 3 - 3 * x * y * y - c) < 1e-9
ALT = ("Four square panels with the principal axes. First: an ellipse, wider than tall. Second: two pairs of "
       "hyperbola branches, left and right, and up and down, sharing two dashed asymptotes through the centre. Third: "
       "two vertical parallel lines. Fourth: no indicatrix, and in grey six curved branches in six sectors, the "
       "level curves of the monkey saddle.")


def frame(ax):
    ax.view(-L, L, -L, L)
    ax.path([(-L, 0), (L, 0)], color="muted", width=0.3)
    ax.path([(0, -L), (0, L)], color="muted", width=0.3)
    ax.label((L, 0), r"\xi", pos="below left", size="footnotesize")
    ax.label((0, L), r"\eta", pos="below right", size="footnotesize")


@figure("g3-gmap-dupin", size=(FULL, 1.75), panels=4, alt=ALT)
def dupin(a, b, c, d):
    for ax in (a, b, c, d):
        frame(ax)
    a.path(ellipse(2, 1), color="accent", width=1.0, closed=True)
    for br in hyperbolas(1, -2):
        b.path(br, color="accent", width=1.0)
    s = 1 / math.sqrt(2)
    for sg in (1, -1):
        b.path([(-L, -sg * s * L), (L, sg * s * L)], color="muted", width=0.4, dash="dashed")
    for x in (1, -1):
        c.path([(x, -L), (x, L)], color="accent", width=1.0)
    for sg in (1, -1):
        for br in cubic(sg):
            d.path(br, color="muted", width=0.7)
