"""N20, Chapter 10, fig:vrfd-excess. A nearly flat curve in a disc with the line T, and a curve of small height with steep tangents.

The program computes the excess of both curves for the horizontal line: it is small in (a) and large in (b), although the height in (b)
is smaller.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def flat(x):
    return 0.1 * np.sin(2.6 * x) + 0.05 * x * x


def steep(x):
    return 0.05 * np.sin(36 * x)


def cut(f, n=40001):
    x = np.linspace(-1, 1, n)
    y = f(x)
    k = x * x + y * y < 1
    return np.stack([x[k], y[k]], axis=1)


def excess(f):
    d = np.diff(cut(f), axis=0)
    l = np.hypot(d[:, 0], d[:, 1])
    return float((2 * (d[:, 1] / l) ** 2 * l).sum())


assert excess(flat) < 0.13 and excess(steep) > 2, (excess(flat), excess(steep))
assert abs(cut(steep)[:, 1]).max() < 0.5 * abs(cut(flat)[:, 1]).max()
X0 = -0.12
SLOPE = 0.26 * math.cos(2.6 * X0) + 0.1 * X0
ALT = ("(a) A circle with a dashed horizontal line T through its center. A curve through the center stays close to the line. At one "
       "point its tangent is drawn, and the small angle with the line has the name beta. (b) The same circle and line. A wave with many short "
       "periods stays very close to the line, but its sides are steep.")


@figure("n20-vrfd-excess", size=(FULL * 0.9, 2.25), panels=2, share=True, alt=ALT)
def draw(a, b):
    for c, f in ((a, flat), (b, steep)):
        c.circle((0, 0), 1, color="muted", width=0.7)
        c.segment((-1.12, 0), (1.12, 0), color="muted", width=0.7, dash="dashed")
        p = cut(f, 401)
        c.path(p, color="accent", width=1.3)
        c.label((1.12, 0), "T", pos="right", gap=2)
    p = np.array([X0, flat(X0)])
    v = np.array([1, SLOPE]) / math.hypot(1, SLOPE)
    zero = p - v * p[1] / v[1]
    a.segment(zero - 0.35 * v, zero + 0.95 * v, color="ink", width=0.8)
    a.angle(zero, (1, 0), zero + v, r=26)
    a.label(zero + (0.42, 0.045), r"\beta", pos="right", gap=0, size="footnotesize")
