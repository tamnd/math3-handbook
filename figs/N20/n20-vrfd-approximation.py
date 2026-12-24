"""N20, Chapter 10, fig:vrfd-approximation. A curve that is a graph over most of a disc D, and a Lipschitz function f.

The curve is y = g(x) with two changes: a fold (it is no graph there) and a narrow spike. Outside the two shaded strips the slope of g is
small. The function f is g outside the strips and linear in them. The program checks the slopes, that the fold has three points over
one x, and that the curve does not cross itself.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

FOLD, SPIKE = (-0.42, 0.13), (0.45, 0.07)


def g(x):
    return 0.07 * np.sin(3.1 * x + 0.4)


def fold(n=121):
    s = np.linspace(-1, 1, n)
    b = (1 - s * s) ** 2
    x = FOLD[0] + FOLD[1] * (s - 2.6 * s * b)
    return np.stack([x, g(x) + 0.75 * s * b], axis=1)


def spike(n=81):
    s = np.linspace(-1, 1, n)
    x = SPIKE[0] + SPIKE[1] * s
    return np.stack([x, g(x) + 0.27 * (1 - s * s) ** 2], axis=1)


def graph(a, b, n=61):
    x = np.linspace(a, b, n)
    return np.stack([x, g(x)], axis=1)


S = [(FOLD[0] - FOLD[1], FOLD[0] + FOLD[1]), (SPIKE[0] - SPIKE[1], SPIKE[0] + SPIKE[1])]
CURVE = np.vstack([graph(-1.12, S[0][0]), fold()[1:-1], graph(S[0][1], S[1][0]), spike()[1:-1], graph(S[1][1], 1.12)])
assert max(abs(0.217 * math.cos(3.1 * x + 0.4)) for x in np.linspace(-1.12, 1.12, 400)) < 0.25
assert all(abs((g(b) - g(a)) / (b - a)) < 0.25 for a, b in S)
f = fold(2001)
assert (np.diff(f[:, 0]) < 0).any() and (np.diff(np.sign(f[:, 0] - FOLD[0])) != 0).sum() >= 3
assert f[:, 0].min() > S[0][0] - 1e-9 and f[:, 0].max() < S[0][1] + 1e-9
assert np.abs(np.diff(spike()[:, 1]) / np.diff(spike()[:, 0])).max() > 3


def crosses(p):
    a, b = p[:-1], p[1:]
    for i in range(len(a)):
        for j in range(i + 2, len(a)):
            d, e, w = b[i] - a[i], b[j] - a[j], a[j] - a[i]
            k = d[0] * e[1] - d[1] * e[0]
            if abs(k) > 1e-15 and 0 < (w[0] * e[1] - w[1] * e[0]) / k < 1 and 0 < (w[0] * d[1] - w[1] * d[0]) / k < 1:
                return True
    return False


assert not crosses(CURVE)
ALT = ("A curve runs from left to right above a horizontal line, which is the disc D. Most of the curve is nearly flat. In a first shaded strip it "
       "folds back like the letter S. In a second narrow strip it has a sharp peak. In both strips a dashed line "
       "joins the ends of the flat parts.")


@figure("n20-vrfd-approximation", size=(FULL * 0.95, 1.95), alt=ALT)
def draw(c):
    for a, b in S:
        c.region([(a, -0.42), (b, -0.42), (b, 0.42), (a, 0.42)], color="ink", k=0.88)
    c.path(CURVE, color="accent", width=1.4)
    for a, b in S:
        c.segment((a, g(a)), (b, g(b)), color="ink", width=1.0, dash="densely dashed")
    c.segment((-1, -0.42), (1, -0.42), color="ink", width=0.9)
    for x in (-1, 1):
        c.tick((x, -0.42), (0, 1), length=5)
    c.label((0.02, -0.42), "D", pos="below", gap=4)
    c.label((1.12, g(1.12)), "M", pos="right", color="accent", gap=3)
    x = S[0][1]
    c.label((x + 0.05, 0.16), "f", pos="above right", gap=1)
    c.segment((x + 0.055, 0.165), (FOLD[0] + 0.095, g(FOLD[0] + 0.1) + 0.012), color="muted", width=0.5)
