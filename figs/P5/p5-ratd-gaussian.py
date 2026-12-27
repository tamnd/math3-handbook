"""P5, Chapter 11, fig:ratd-gaussian. The bound for a normal variable with the variance 1, and some quantizers.

The program runs Lloyd's method for 2, 3, 4 and 8 cells from equally spaced points, 4000 rounds, with exact integrals
of the normal law. It computes the entropy and the squared error of the grids with the widths 2 and 1, where 0 is an edge
of a cell. It checks that all points lie above the bound.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def cell(a, b):
    """The chance of [a, b) and the integrals of x and x^2 over it, for the normal law."""
    def big(x):
        return 0.5 * math.erfc(-x / math.sqrt(2))

    def f(x):
        return 0.0 if math.isinf(x) else math.exp(-x * x / 2) / math.sqrt(2 * math.pi)

    def xf(x):
        return 0.0 if math.isinf(x) else x * f(x)

    p = big(b) - big(a)
    return p, f(a) - f(b), p + xf(a) - xf(b)


def lloyd(k):
    c = np.linspace(-1.5, 1.5, k)
    for _ in range(4000):
        e = [-math.inf, *((c[1:] + c[:-1]) / 2), math.inf]
        parts = [cell(a, b) for a, b in zip(e, e[1:])]
        c = np.array([m / p for p, m, _ in parts])
    return sum(s - m * m / p for p, m, s in parts)


def grid(w):
    parts = [(cell(k * w, (k + 1) * w), (k + 0.5) * w) for k in range(-30, 30)]
    entropy = -sum(p * math.log2(p) for (p, _, _), _ in parts if p > 0)
    return entropy, sum(s - 2 * c * m + c * c * p for (p, m, s), c in parts)


FIXED = {k: (lloyd(k), math.log2(k)) for k in (2, 3, 4, 8)}
GRID = {w: grid(w)[::-1] for w in (2, 1)}
assert np.allclose([FIXED[k][0] for k in (2, 3, 4, 8)], [0.36338, 0.19017, 0.11748, 0.03455], atol=1e-4)
assert np.allclose(GRID[1], [0.08333, 2.1048], atol=1e-4) and np.allclose(GRID[2], [0.33625, 1.2677], atol=1e-4)
assert all(r > 0.5 * math.log2(1 / d) + 0.1 for d, r in [*FIXED.values(), *GRID.values()])

ALT = ("A falling curve over the squared error D from 0 to 1. It is very high near 0, has the height 1 at D = 0.25 and ends "
       "at 0 for D = 1. Four full points for 2, 3, 4 and 8 cells lie above the curve, at the heights 1, 1.58, 2 and 3. Two "
       "hollow points for the grids of the widths 2 and 1 lie above the curve too, at the heights 1.27 and 2.10.")


@figure("p5-ratd-gaussian", size=(FULL, 2.7), aspect="auto", alt=ALT)
def gaussian(c):
    c.axes(0, 1, 0, 3.4, xlabel="D", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[1, 2, 3], origin=(0, 0), over=0.03,
           zero="")
    d = 2 ** (-2 * np.linspace(0, 3.35, 160))
    c.curve([(x, -0.5 * math.log2(x)) for x in d])
    c.label((0.62, 0.345), "\\tfrac12 \\log \\tfrac1D", pos="above right", color="accent", gap=4)
    for k, p in FIXED.items():
        c.point(p, color="ink", r=2.2)
        c.label(p, str(k), pos="right", size="footnotesize", gap=5)
    for w, p in GRID.items():
        c.point(p, color="ink", r=2.2, hollow=True)
        c.label(p, f"\\Delta = {w}", pos="above right", size="footnotesize", gap=4)
