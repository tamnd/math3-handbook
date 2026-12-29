"""G26, Chapter 11, fig:mnkp-caps. Two densities on the circle and their cosine transforms divided by 4.

Panel (a): f = 1 + cos(2 theta)/2 and Cf/4 = 1 + cos(2 phi)/6. Panel (b): f = 1 + cos(4 theta)/2 and
Cf/4 = 1 - cos(4 phi)/30. Each function g on the circle is drawn as the polar curve r = g(u(theta)), with the
origin as a dot. The program computes Cf(u(phi)), the integral of |cos(theta - phi)| f(u(theta)) over
[0, 2 pi], by the midpoint rule, and checks the two closed forms of ex:mnkp-plane-cosine with
lambda_1 = 4/3 and lambda_2 = -4/15.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 4000
TH = (np.arange(N) + 0.5) * 2 * math.pi / N


def cosine_transform(f, phi):
    return float(np.sum(np.abs(np.cos(TH - phi)) * f(TH)) * 2 * math.pi / N)


CASES = [
    (lambda t: 1 + 0.5 * np.cos(2 * t), lambda p: 1 + np.cos(2 * p) / 6),
    (lambda t: 1 + 0.5 * np.cos(4 * t), lambda p: 1 - np.cos(4 * p) / 30),
]
for k, lam in ((1, 4 / 3), (2, -4 / 15)):
    assert abs(4 * (-1) ** (k + 1) / (4 * k * k - 1) - lam) < 1e-12
for f, g in CASES:
    for phi in np.linspace(0, math.pi, 37):
        assert abs(cosine_transform(f, phi) / 4 - g(phi)) < 1e-6

ALT = ("Two panels, each with two closed curves around the origin. Left: a dark curve, longer "
       "along the horizontal axis, with a waist at the vertical axis, with radius from one half to three halves, and a coloured curve that is almost "
       "a circle, with radius from five sixths to seven sixths. Right: a dark curve with four lobes along the axes, "
       "with radius from one half to three halves, and a coloured curve that is almost the unit circle.")

PHI = np.linspace(0, 2 * math.pi, 241)


def polar(g):
    r = g(PHI)
    return [(float(x), float(y)) for x, y in zip(r * np.cos(PHI), r * np.sin(PHI))]


@figure("g26-mnkp-caps", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def capsfig(a, b):
    for ax, (f, g) in zip((a, b), CASES):
        ax.view(-1.75, 1.95, -1.6, 1.6)
        ax.curve(polar(f), color="ink", width=1.0)
        ax.curve(polar(g), color="accent", width=1.2)
        ax.point((0.0, 0.0), "0", pos="below left")
    a.label((1.5, 0.0), "f", pos="right", size="footnotesize")
    a.label((0.0, 5 / 6), r"\tfrac14 Cf", pos="above", size="footnotesize")
    r45 = (1 + 1 / 30) / math.sqrt(2)
    b.label((1.5, 0.0), "f", pos="right", size="footnotesize")
    b.label((r45, r45), r"\tfrac14 Cf", pos="above right", size="footnotesize")
