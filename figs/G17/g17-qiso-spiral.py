"""G17, Chapter 2, fig:qiso-spiral.

The spiral t(cos log t, sin log t) for 1 <= t <= T = e^(2 pi) = 535.49, and the segment from (1, 0) to (T, 0). Left: all
of it, in units of T. The point for t = T e^(-pi/2) is (0, -0.2079 T). Right: the part near 0, enlarged by the factor
e^pi = 23.14. The spiral satisfies gamma(e^(-pi) t) = -e^(-pi) gamma(t), so the enlarged part is the same curve, turned
by pi.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = math.exp(2 * math.pi)


def gamma(t):
    return np.array([t * math.cos(math.log(t)), t * math.sin(math.log(t))])


rng = np.random.default_rng(1)
for s, t in rng.uniform(1, T, (400, 2)):
    d = np.linalg.norm(gamma(s) - gamma(t))
    assert abs(s - t) * (1 - 1e-9) <= d <= math.sqrt(2) * abs(s - t) * (1 + 1e-9)
LOW = T * math.exp(-math.pi / 2)
assert np.allclose(gamma(LOW), (0, -LOW)) and np.isclose(LOW / T, 0.2079, rtol=1e-3)
assert np.allclose(gamma(100 * math.exp(-math.pi)), -math.exp(-math.pi) * gamma(100))
ALT = ("Two panels. On the left, a curve starts near the left end of a horizontal segment, turns once below it, and "
       "ends at the right end of the segment. A dashed line shows how far the curve is below the segment. On the right, "
       "the part near the left end, enlarged, shows the same curve turned by half a turn.")


@figure("g17-qiso-spiral", size=(FULL, 1.55), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def spiral(a, b):
    us = np.linspace(0, 2 * math.pi, 500)
    a.view(-0.12, 1.1, -0.4, 0.1)
    curve = np.array([gamma(math.exp(u)) / T for u in us])
    a.path([(1 / T, 0), (1, 0)], color="ink", width=0.8)
    a.curve(curve)
    a.path([(0, 0), (0, -LOW / T)], color="muted", width=0.7, dash="dashed")
    a.point((0, -LOW / T), r=2.0)
    a.point((1, 0), r'\gamma(T)', pos="above", r=1.7)
    a.label((0.02, -0.12), "0.2079\\,T", pos="right", size="footnotesize")
    z = math.exp(math.pi) / T
    b.view(-1.1, 0.3, -0.1, 0.4)
    small = np.array([gamma(math.exp(u)) * z for u in us if math.exp(u) * z < 1.0001])
    b.path([(z, 0), (0.3, 0)], color="ink", width=0.8)
    b.curve(small)
    more = np.array([gamma(math.exp(u)) * z for u in np.linspace(math.pi, math.pi + 0.35, 40)])
    b.curve(more)
    b.point((z, 0), r"\gamma(1)", pos="below", r=1.7)
