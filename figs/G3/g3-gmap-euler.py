"""G3, Chapter 5, fig:gmap-euler.

The normal curvature k_n(theta) = k1 cos^2 theta + k2 sin^2 theta of thm:gmap-euler for 0 <= theta <= pi, where theta
is the angle from the first principal direction. Left: an elliptic point with k1 = 2 and k2 = 0.5. Right: a
hyperbolic point with k1 = 1 and k2 = -2, where k_n vanishes in the two asymptotic directions tan^2 theta = -k1/k2.

The method: the program checks that the maximum and the minimum of k_n on a fine grid are k1 and k2, at 0 and pi/2,
that the mean of k_n over a period is (k1 + k2)/2, and that k_n vanishes at the asymptotic directions.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

CASES = [(2.0, 0.5), (1.0, -2.0)]


def kn(k1, k2, t):
    return k1 * math.cos(t) ** 2 + k2 * math.sin(t) ** 2


TS = np.linspace(0, math.pi, 721)
for k1, k2 in CASES:
    vals = np.array([kn(k1, k2, t) for t in TS])
    assert abs(vals.max() - k1) < 1e-12 and abs(vals.min() - k2) < 1e-5
    assert abs(TS[vals.argmax()]) < 1e-12 and abs(TS[vals.argmin()] - math.pi / 2) < 1e-12
    assert abs(vals[:-1].mean() - (k1 + k2) / 2) < 1e-9
T0 = math.atan(math.sqrt(-CASES[1][0] / CASES[1][1]))
assert abs(kn(*CASES[1], T0)) < 1e-12 and abs(kn(*CASES[1], math.pi - T0)) < 1e-12
SX = 1.1                                    # the horizontal scale, so that the panels are not too flat
ALT = ("Two graphs of the normal curvature against the angle from 0 to pi. Left: a wave between 2 and 0.5, "
       "highest at 0 and pi and lowest at pi over 2, always positive. Right: a wave between 1 and minus 2 that "
       "crosses zero twice, at about 35 and 145 degrees, the asymptotic directions.")


@figure("g3-gmap-euler", size=(FULL, 2.0), panels=2, alt=ALT)
def euler(a, b):
    for ax, (k1, k2) in zip((a, b), CASES):
        ax.axes(0, SX * math.pi + 0.3, min(k2, 0) - 0.4, max(k1, 0) + 0.5, xlabel=r"\theta", ylabel=r"k_n",
                xticks=(), yticks=(), zero="")
        ax.path([(SX * t, kn(k1, k2, t)) for t in TS], color="accent", width=1.1)
        for y, name in ((k1, "k_1"), (k2, "k_2")):
            ax.path([(0, y), (SX * math.pi, y)], color="muted", width=0.3, dash="dashed")
            ax.label((0, y), name, pos="left", size="footnotesize")
        for t, name in ((math.pi / 2, r"\tfrac{\pi}{2}"), (math.pi, r"\pi")):
            ax.tick((SX * t, 0))
            ax.label((SX * t, 0), name, pos="below", size="footnotesize")
    b.point((SX * T0, 0), r"\theta_0", pos="above right")
    b.point((SX * (math.pi - T0), 0), r"\pi - \theta_0", pos="above left")
