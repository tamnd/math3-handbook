"""P7, Chapter 12, fig:cvlm-prekopa. Two densities f and g on the line, and the least function q with
q((x + y)/2) >= sqrt(f(x) g(y)) for all x and y. The program finds q(z) as the largest value over all pairs of a grid with
this middle point, and its area.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def normal(x, m, s):
    return np.exp(-(((x - m) / s) ** 2) / 2) / (s * math.sqrt(2 * math.pi))


def least(step):
    x = np.arange(round(12 / step) + 1) * step - 6
    f = 0.5 * normal(x, -2.6, 0.35) + 0.5 * normal(x, -1, 0.5)
    g = normal(x, 1.8, 0.4)
    q = np.zeros(2 * len(x) - 1)   # the middle points are the grid with half the step
    for i, v in enumerate(np.sqrt(f)):
        np.maximum(q[i:i + len(x)], v * np.sqrt(g), out=q[i:i + len(x)])
    return x, f, g, np.arange(len(q)) * step / 2 - 6, q


X, F, G, Z, Q = least(0.01)
AREA = float(Q.sum()) * 0.005
assert abs(F.sum() * 0.01 - 1) < 1e-6 and abs(G.sum() * 0.01 - 1) < 1e-6
assert abs(AREA - 1.19) < 5e-3 and abs(float(least(0.02)[4].sum()) * 0.01 - AREA) < 1e-3


def part(x, y, a, b, every):
    return [(float(u), float(v)) for u, v in zip(x[::every], y[::every]) if a <= u <= b]


ALT = ("Three curves over the line. The solid curve has two humps, at -2.6 and -1. The dashed curve is one narrow bell at 1.8 with the "
       "height 1. The thick colored curve lies between them, with a hump of the height 0.76 at -0.4 and a lower one at 0.4.")


@figure("p7-cvlm-prekopa", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def prekopa(c):
    c.axes(-4, 3.4, 0, 1.08, xlabel="x", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0.5, 1], origin=(-4, 0), over=0.0, zero="")
    c.curve(part(X, F, -4, 3.4, 4), color="ink", width=0.9)
    c.curve(part(X, G, -4, 3.4, 4), color="ink", width=0.9, dash="dashed")
    c.curve(part(Z, Q, -4, 3.4, 8), width=1.8)
    c.label((-2.95, 0.36), "f", pos="center")
    c.label((2.35, 0.75), "g", pos="center")
    c.label((-0.4, 0.87), "q", pos="center", color="accent")
