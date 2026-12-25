"""G8, Chapter 4, fig:rcur-gauss-bonnet.

The torus R^2/(2 pi Z)^2 with the metric e^{2u}(dx^2 + dy^2), u = cos x cos y/4. Its curvature is K = e^{-2u} cos x cos y/2.
(a) K on the square of side 2 pi, one colour for each of 28 x 28 cells: dark for the greatest value, light for the least one.
(b) The integrals of K dA over the parts with K > 0 and K < 0, and over the torus.

The program checks -Laplace(u) = cos x cos y/2 by differences, and the integrals 4, -4 and 0 on a grid of 400 x 400 midpoints.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def u(x, y):
    return math.cos(x) * math.cos(y) / 4


def K(x, y):
    return math.exp(-2 * u(x, y)) * math.cos(x) * math.cos(y) / 2


for x, y in ((0.3, 1.1), (2.0, 4.0), (5.0, 0.7)):
    h = 1e-3
    lap = (u(x + h, y) + u(x - h, y) + u(x, y + h) + u(x, y - h) - 4 * u(x, y)) / h ** 2
    assert abs(-math.exp(-2 * u(x, y)) * lap - K(x, y)) < 1e-6
T = 2 * math.pi
m = (np.arange(400) + 0.5) * T / 400
X, Y = np.meshgrid(m, m)
D = np.cos(X) * np.cos(Y) / 2 * (T / 400) ** 2
PLUS, MINUS = D[D > 0].sum(), D[D < 0].sum()
assert abs(PLUS - 4) < 1e-3 and abs(MINUS + 4) < 1e-3 and abs(D.sum()) < 1e-12
TOP, LOW = K(0, 0), K(math.pi, 0)
assert abs(TOP - 0.5 * math.exp(-0.5)) < 1e-12 and abs(LOW + 0.5 * math.exp(0.5)) < 1e-12
ALT = ("Two panels. On the left a square with dark regions at the corners and in the centre and light regions at the middles "
       "of the sides. Lines separate them. On the right a bar up to 4, a bar down to -4 and a point at 0 for the sum. "
       "A dashed line is far above at 12.57.")


@figure("g8-rcur-gauss-bonnet", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def gauss_bonnet(a, b):
    p = Plot(a, (0, T), (0, T), xlabel="x", ylabel="y", xticks=[(math.pi, r"\pi"), (T, r"2\pi")],
             yticks=[(math.pi, r"\pi"), (T, r"2\pi")], W=2.3, H=2.3)
    n = 28
    for i in range(n):
        for j in range(n):
            k = K((i + 0.5) * T / n, (j + 0.5) * T / n)
            f = 0.5 - 0.5 * k / TOP if k > 0 else 0.5 + 0.5 * k / LOW
            q = [p.at((s * T / n, t * T / n)) for s, t in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
            c = tint("accent", 0.05 + 0.92 * f)
            a.path(q, color=c, width=0.3, closed=True, fill=c)
    for c in (math.pi / 2, 3 * math.pi / 2):
        p.path([(c, 0), (c, T)], color="ink", width=0.6)
        p.path([(0, c), (T, c)], color="ink", width=0.6)
    p.path([(0, 0), (T, 0), (T, T), (0, T), (0, 0)], color="ink", width=0.7)
    p.label((math.pi, math.pi), "K > 0", pos="center", gap=0)
    for c in ((math.pi, 0.75), (math.pi, T - 0.75)):
        p.label(c, "K < 0", pos="center", gap=0)
    q = Plot(b, (0, 3), (-6, 15), yticks=[(-4, "-4"), (4, "4"), (4 * math.pi, r"4\pi")], W=2.8, H=2.3,
             origin=(0, 0))
    q.path([(0, 4 * math.pi), (3, 4 * math.pi)], color="muted", width=0.8, dash="dashed")
    q.bar(0.6, 0.6, 0, PLUS, tint("accent", 0.2))
    q.bar(1.5, 0.6, MINUS, 0, tint("accent", 0.8))
    q.dot((2.4, 0), color="ink", r=2.0)
    q.label((0.6, PLUS), "K > 0", pos="above")
    q.label((1.5, 0), "K < 0", pos="above")
    q.label((2.4, 0), r"\text{sum}", pos="above")
