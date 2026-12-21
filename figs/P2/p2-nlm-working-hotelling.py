"""P2, Chapter 12, fig:nlm-working-hotelling (08-nlm-ellipsoids.md). The Working-Hotelling band of the spring.

With s = sqrt(1.9/3) and q(x) = 1/5 + (x - 3)^2/10, the inner band is y-hat -+ 3.182 s sqrt(q(x)) and the outer band
y-hat -+ 4.371 s sqrt(q(x)), where 4.371 = sqrt(2 F_{2,3,0.05}). The thin lines come from 16 points equally spaced in
angle on the boundary of the 95 percent confidence ellipse. The program checks t_{3,0.025} = 3.182 by integration,
the formula for q(x), that both bands are narrowest at x = 3, and that every thin line stays inside the outer band on
a grid of x from 0 to 6.
"""

import math

import numpy as np
from nlmkit import SPRING, SY, ellipse, ols

from mhb.figlib import FULL, figure, style

B, E = ols(SPRING, SY)
S = math.sqrt(E @ E / 3)
G = np.linalg.inv(SPRING.T @ SPRING)
T, W = 3.182, math.sqrt(2 * 9.552)


def tdens(u, k=3):
    return math.gamma((k + 1) / 2) / (math.sqrt(k * math.pi) * math.gamma(k / 2)) * (1 + u * u / k) ** (-(k + 1) / 2)


GRID = np.linspace(T, 400, 400001)
assert abs(np.trapezoid([tdens(u) for u in GRID], GRID) - 0.025) < 1e-4


def q(x):
    return 1 / 5 + (x - 3) ** 2 / 10


XS = np.linspace(0, 6, 241)
for x in XS:
    v = np.array([1, x])
    assert abs(v @ G @ v - q(x)) < 1e-12
assert min(XS, key=q) == 3
LINES = ellipse(B, G, W * W * S * S, n=17)[:-1]
for b0, b1 in LINES:
    assert all(abs(b0 + b1 * x - B[0] - B[1] * x) <= W * S * math.sqrt(q(x)) + 1e-9 for x in XS)
ALT = ("Five points with a rising line. A narrow waist-shaped band lies round the line, and a wider waist-shaped "
       "band round that. Thin grey lines cross near the middle and fan out, and all of them stay inside the wide "
       "band.")


def band(m):
    up = [(x, B[0] + B[1] * x + m * S * math.sqrt(q(x))) for x in XS]
    down = [(x, B[0] + B[1] * x - m * S * math.sqrt(q(x))) for x in XS[::-1]]
    return up + down


@figure("p2-nlm-working-hotelling", size=(FULL, 2.4), aspect="auto", alt=ALT)
def wh(a):
    a.axes(0, 6, -3, 11, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4, 5, 6], yticks=[0, 2, 4, 6, 8, 10],
           origin=(0, 0), zero="0", over=0.3, halo=True)
    a.region(band(W), color="series2", edge="series2", width=style.CONSTR)
    a.region(band(T), color="series1", edge="series1", width=style.CONSTR)
    for b0, b1 in LINES:
        a.segment((0, b0), (6, b0 + 6 * b1), color="muted", width=style.CONSTR)
    a.segment((0, B[0]), (6, B[0] + 6 * B[1]), color="ink", width=style.VECTOR)
    for x, y in zip(SPRING[:, 1], SY):
        a.point((x, y), color="ink", r=1.6)
    a.label((6, B[0] + 6 * B[1] + W * S * math.sqrt(q(6))), r"\text{Working-Hotelling}", pos="right",
            size="footnotesize", color="series2")
    a.label((6, B[0] + 6 * B[1] + T * S * math.sqrt(q(6))), r"\text{pointwise}", pos="right", size="footnotesize",
            color="series1")
