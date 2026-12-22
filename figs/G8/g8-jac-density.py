"""G8, Chapter 5, fig:jac-density.

theta^(1/2) along the rays of S^2 x R whose velocity has the part s along S^2, where theta = t sin(st)/s, for (a) s = 1 and (b) s = 1/2, up to
the first conjugate point pi/s. The dashed curve is sn_k with k = s^2/2 = Ric/2, the solution of y'' = -(Ric/2) y with y(0) = 0, y'(0) = 1.

The program computes theta as the determinant of the diagonal matrix with the entries sin(st)/s and t, checks by differences that theta^(1/2) is concave with
(theta^(1/2))'' <= -(s^2/2) theta^(1/2), and that it lies below the dashed curve.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure


def root(s, t):
    return math.sqrt(max(0.0, np.linalg.det(np.diag([math.sin(s * t) / s, t]))))


def bound(s, t):
    w = s / math.sqrt(2)
    return math.sin(w * t) / w


for s in (1.0, 0.5):
    for t in np.linspace(0.05, 0.97, 30) * math.pi / s:
        h = 1e-4
        second = (root(s, t + h) - 2 * root(s, t) + root(s, t - h)) / h ** 2
        assert second <= -s * s / 2 * root(s, t) + 1e-5 and root(s, t) < bound(s, t)
ALT = ("Two panels of the same shape. In each a solid curve rises from 0, bends down and comes back to 0 at the end. A dashed curve starts "
       "with it and stays above it.")


@figure("g8-jac-density", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def picture(a, b):
    for ax, s, ticks, ys in ((a, 1.0, [(math.pi / 2, r"\tfrac{\pi}{2}"), (math.pi, r"\pi")], [(1, "1")]),
                             (b, 0.5, [(math.pi, r"\pi"), (2 * math.pi, r"2\pi")], [(1, "1"), (2, "2")])):
        end = math.pi / s
        p = Plot(ax, (0, 1.05 * end), (0, 1.6 / s), xlabel="t", ylabel=r"\theta^{1/2}", xticks=ticks, yticks=ys)
        p.f(lambda t: bound(s, t), 0, end, color="muted", width=1.0, dash="dashed")
        ts = end * (1 - np.linspace(1, 0, 121) ** 2)
        p.path([(t, root(s, t)) for t in ts], color="accent", width=1.4)
