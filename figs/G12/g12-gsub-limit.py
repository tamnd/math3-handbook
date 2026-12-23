"""G12, Chapter 3, fig:gsub-limit.

(a) Three logarithms X_k with their multiples up to m_k X_k, where m_k is the largest integer with m_k |X_k| <= t. (b)
The line of slope sqrt 2 on the torus for |t| <= 5.5, in the square with the center (0, 0), and its returns to the
vertical axis.

The program checks the choice of m_k, that the last multiples come closer to t X, and that the returns n sqrt 2 modulo 1
for |n| <= 5 are the points of the drawn line on the axis.
"""

import math

import numpy as np

from g12gsubkit import pieces, square
from mhb.figlib import FULL, figure

T, ANGLE = 1.5, 20.0


def unit(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


X = unit(ANGLE)
LOGS = [(0.62, 80.0), (0.40, 53.0), (0.21, 33.0)]
MULT = []
for r, deg in LOGS:
    m = math.floor(T / r)
    assert m * r <= T < (m + 1) * r and T - m * r <= r
    MULT.append([j * r * unit(deg) for j in range(1, m + 1)])
gaps = [np.linalg.norm(pts[-1] - T * X) for pts in MULT]
assert gaps[0] > gaps[1] > gaps[2]
R2 = math.sqrt(2)
LINE = pieces(R2, -5.5, 5.5, lo=-0.5)
RET = sorted(n * R2 - round(n * R2) for n in range(-5, 6) if n)
hits = sorted(p[1] + (q - p)[1] * (0 - p[0]) / (q - p)[0] for p, q in LINE if p[0] < 0 < q[0])
assert np.allclose(hits, sorted(RET + [0.0]), atol=1e-9)
ALT = ("On the left a circle and three rays of dots from its center. The rays turn toward an arrow X, and the dots get "
       "closer together. On the right a square with parallel steep lines. Dots on the vertical axis show where the "
       "lines meet it. The line through the center is thicker.")


@figure("g12-gsub-limit", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def limit(l, r):
    l.arc((0, 0), T, -12, 102, color="muted", width=0.7)
    l.path([(0, 0), 1.75 * X], color="accent", width=0.6, dash="dashed")
    l.arrow((0, 0), X, color="accent", width=1.5)
    l.label(X, "X", pos="below right", gap=4, color="accent")
    l.point(T * X, "tX", pos="below right", gap=4)
    for k, (pts, (rad, deg)) in enumerate(zip(MULT, LOGS), 1):
        l.path([(0, 0), pts[-1]], color="muted", width=0.4)
        for p in pts:
            l.point(p, r=1.5)
        l.label(pts[-1], f"m_{k}X_{k}", pos="left" if k == 2 else deg, gap=5 if k == 2 else 8)
    l.label(MULT[0][0], "X_1", pos="left", gap=4)
    l.point((0, 0), "0", pos="below", gap=4)
    square(r, -0.5)
    r.path([(0, -0.5), (0, 0.62)], color="ink", width=0.7, arrow="->")
    r.label((0, 0.62), "(0, 1)", pos="left", gap=4)
    for p, q in LINE:
        r.path([p, q], color="accent", width=1.7 if p[1] * q[1] < 0 and abs(p[0] + q[0]) < 1e-9 else 0.6)
    for h in RET:
        r.point((0, h), r=1.5)
    r.point((0, 0), r=2.2)
    r.label((0.5 / R2, 0.5), "L", pos="above", gap=4, color="accent")
