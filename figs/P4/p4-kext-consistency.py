"""P4, Chapter 1, fig:kext-consistency. Two marginals of the Gaussian family with the covariance min(s, t) agree.

numpy seed 3. Panel (a) draws the pairs (y_1, y_3) of 500 vectors from mu_{1,2,3} = N(0, K) with K = min(s, t) on
the times 1, 2, 3, with the level curves q = 1, 4, 9 of the quadratic form of mu_{1,3} = N(0, [[1, 1], [1, 3]]).
Panel (b) draws, on the line y_1 = 0.5, the density of mu_{1,2,3} integrated over y_2 by the trapezoid rule on
[-12, 12] (points) and the density of mu_{1,3} (curve). The program checks that they agree to 1e-9 at each point, and
that the density at (0.5, 1) is 0.093299.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

K3 = np.array([[1.0, 1, 1], [1, 2, 2], [1, 2, 3]])
K2 = np.array([[1.0, 1], [1, 3]])
rng = np.random.default_rng(3)
Y = rng.standard_normal((500, 3)) @ np.linalg.cholesky(K3).T


def density(y, K):
    y = np.asarray(y, float)
    return math.exp(-0.5 * y @ np.linalg.solve(K, y)) / math.sqrt((2 * math.pi) ** len(y) * np.linalg.det(K))


def integrated(y1, y3, n=24000, r=12.0):
    h = 2 * r / n
    s = 0.0
    for k in range(n + 1):
        w = 0.5 if k in (0, n) else 1.0
        s += w * density((y1, -r + k * h, y3), K3)
    return s * h


Y3S = np.arange(-3, 5.01, 0.5)
PTS = [(float(y3), integrated(0.5, y3, n=4000)) for y3 in Y3S]
for y3, v in PTS:
    assert abs(v - density((0.5, y3), K2)) < 1e-9
assert abs(density((0.5, 1.0), K2) - 0.093299) < 5e-7
assert Y.shape == (500, 3)

ALT = ("Two panels. (a) A cloud of 500 points tilted up to the right, with three nested ellipses around the "
       "origin. (b) A bell-shaped curve over the line y_1 = 0.5, with dots that lie on the curve.")


def ellipse(q, n=200):
    L = np.linalg.cholesky(K2)
    a = np.linspace(0, 2 * math.pi, n)
    pts = (L @ np.vstack([np.cos(a), np.sin(a)])) * math.sqrt(q)
    return list(zip(pts[0].tolist(), pts[1].tolist()))


@figure("p4-kext-consistency", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def consistency(a, b):
    a.axes(-3.5, 3.5, -6, 6, xlabel="y_1", ylabel="y_3", xticks=[-3, 3], yticks=[-5, 5], over=0.2, zero="")
    for y1, _, y3 in Y:
        if abs(y1) <= 3.5 and abs(y3) <= 6:
            a.point((float(y1), float(y3)), color="muted", r=0.55)
    for q in (1, 4, 9):
        a.curve(ellipse(q), color="accent", width=0.8)
    a.segment((0.5, -6), (0.5, 6), color="ink", width=0.4, dash="dashed")
    a.caption = r"$500$ draws of $(y_1, y_3)$"
    b.axes(-3.5, 5.5, 0, 0.12, xlabel="y_3", ylabel="", xticks=[-2, 0, 2, 4], yticks=[0.05, 0.1], over=0.2,
           origin=(-3.5, 0), zero="")
    b.function(lambda y3: density((0.5, y3), K2), -3.5, 5.5, color="accent", width=0.9)
    for y3, v in PTS:
        b.point((y3, v), color="ink", r=1.2)
    b.caption = r"densities on the line $y_1 = 0.5$"
