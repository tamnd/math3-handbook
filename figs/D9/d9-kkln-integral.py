"""D9, Chapter 7, fig:kkln-integral. The integrands of the proof of thm:kkln-talagrand for f = Tribes_{3,5} and the
coordinate 1, against u = rho^2 and divided by a^2 = Inf_1[f]: the exact ||T_rho D_1 f||_2^2 / a^2 (solid), the
bound r^(2(1-u)/(1+u)) of hypercontractivity and Hoelder (dashed) and the weaker r^(1-u) (dotted), r = 49/128.

The exact curve is sum_k w_k u^(k-1) / Inf_1, where w_k is the weight of the sets S containing 1 with |S| = k, from
the Walsh-Hadamard transform in exact fractions. The program checks r = 49/128, the order of the three curves at
each u, and the areas 0.4546, 0.5421 and 0.6428 and the value 2/(1 + L) = 1.0203 of the caption.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style

W, S = 3, 5
N = W * S


def walsh(v):
    v = list(v)
    h = 1
    while h < len(v):
        for i in range(0, len(v), 2 * h):
            for j in range(i, i + h):
                v[j], v[j + h] = v[j] + v[j + h], v[j] - v[j + h]
        h *= 2
    return [Fraction(a, len(v)) for a in v]


COEF = walsh(-1 if any((x >> (W * k)) & 7 == 7 for k in range(S)) else 1 for x in range(1 << N))
LEV = [Fraction(0)] * (N + 1)
for s in range(1 << N):
    if s & 1:
        LEV[bin(s).count("1")] += COEF[s] ** 2
INF = sum(LEV)
assert INF == Fraction(2401, 16384)
R = 49 / 128
assert abs(R * R - float(INF)) < 1e-15
L = math.log(1 / R)


def exact(u):
    return sum(float(LEV[k]) * u ** (k - 1) for k in range(1, N + 1)) / float(INF)


def holder(u):
    return R ** (2 * (1 - u) / (1 + u))


def weak(u):
    return R ** (1 - u)


M = 20000
MID = [(j + 0.5) / M for j in range(M)]
AREA = [sum(g(u) for u in MID) / M for g in (exact, holder, weak)]
assert abs(AREA[0] - 0.4546) < 5e-5 and abs(AREA[1] - 0.5421) < 5e-5 and abs(AREA[2] - 0.6428) < 5e-5
assert abs(AREA[0] - float(sum(LEV[k] / k for k in range(1, N + 1)) / INF)) < 1e-6
assert abs(2 / (1 + L) - 1.0203) < 5e-5
GRID = [i / 200 for i in range(201)]
assert all(exact(u) <= holder(u) + 1e-12 and holder(u) <= weak(u) + 1e-12 for u in GRID)

ALT = ("Three increasing curves over u from 0 to 1, all ending at height 1 at u = 1. The dotted curve starts at "
       "0.38 and is the highest. The dashed curve starts at 0.15 and lies below it. The solid curve starts at 0.15 "
       "too, stays lowest, and rises slowly at first and steeply near u = 1.")


@figure("d9-kkln-integral", size=(3.6, 2.5), aspect="auto", alt=ALT)
def integral(c):
    c.axes(0, 1, 0, 1, xlabel="u", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[0.25, 0.5, 0.75, 1],
           over=0.06, origin=(0, 0), zero="0")
    c.curve([(u, weak(u)) for u in GRID], color="muted", width=style.CURVE, dash="dotted")
    c.curve([(u, holder(u)) for u in GRID], color="series2", width=style.CURVE, dash="dashed")
    c.curve([(u, exact(u)) for u in GRID], color="series1", width=style.CURVE)
    rows = [(0.95, "muted", "dotted", r"r^{1-u}"), (0.85, "series2", "dashed", r"r^{2(1-u)/(1+u)}"),
            (0.75, "series1", None, r"\lVert T_\rho D_1 f \rVert_2^2 / a^2")]
    for y, color, dash, text in rows:
        assert weak(0.5) < y
        c.curve([(0.04, y), (0.12, y)], color=color, width=style.CURVE, dash=dash)
        c.label((0.13, y), text, pos="right", size="footnotesize", halo=True)
