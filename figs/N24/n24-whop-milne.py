"""N24, Chapter 9, fig:whop-milne. The solution J of Milne's equation and the line x + q.

The program uses Hopf's integral formulas for q, H and J, as the package examples/N24/wienerhopf does. It checks J(0) against
1/sqrt(3) and puts J into Milne's equation at two points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

GX, GW = np.polynomial.legendre.leggauss(40)


def integral(f, a, b, pieces):
    h = (b - a) / pieces
    x = np.concatenate([a + h * (p + (GX + 1) / 2) for p in range(pieces)])
    return float(np.sum(np.tile(GW * h / 2, pieces) * f(x)))


def smooth(s):
    """The symbol sigma_1 at the point tan s."""
    q = s * s
    small = (1 / 3 + q / 45 + 2 * q * q / 945 + q ** 3 / 4725) * q
    return np.where(s < 0.05, small, 1 - s / np.tan(s)) / np.sin(s) ** 2


def hopf():
    def f(x):
        q = x * x
        v = 1 / 15 + 2 * q / 315 + q * q / 1575
        return np.where(x < 0.05, 3 * v / (1 + q * v), 3 / q - 1 / np.where(x < 0.05, 1, 1 - x / np.tan(x)))
    return 6 / math.pi ** 2 + integral(f, 0, math.pi / 2, 4) / math.pi


def H(mu):
    log = integral(lambda s: mu * np.log(smooth(s)) / ((mu * np.sin(s)) ** 2 + np.cos(s) ** 2), 0, math.pi / 2, 20)
    return (1 + mu) * math.exp(-log / math.pi)


Q = hopf()
T = np.concatenate([(p + (GX + 1) / 2) / 2 for p in range(2)])
M = 1 - T ** 4
WEIGHT = np.tile(GW / 4, 2) * 4 * T ** 3 / (np.array([H(m) for m in M]) * ((1 - M / 2 * np.log((1 + M) / (1 - M))) ** 2
                                                                            + (math.pi * M / 2) ** 2))


def J(x):
    x = np.atleast_1d(np.asarray(x, float))
    return x + Q - np.exp(-np.outer(x, 1 / M)) @ WEIGHT / (2 * math.sqrt(3))


def milne(x):
    """Half the integral of E_1(|x - y|) J(y): the integral over the cosine first, y = x -+ mu s."""
    total = 0.0
    s = np.concatenate([p + (GX + 1) / 2 for p in range(40)])
    ws = np.tile(GW / 2, 40)
    for m, w in zip((GX + 1) / 2, GW / 2):
        total += w * float(np.sum(ws * np.exp(-s) * J(x + m * s)))
        a = min(x / m, 40)
        r = (GX + 1) / 2 * a
        total += w * float(np.sum(GW / 2 * a * np.exp(-r) * J(x - m * r)))
    return total / 2


assert np.isclose(Q, 0.7104460896, atol=1e-9) and np.isclose(J(0)[0], 1 / math.sqrt(3), atol=1e-7)
assert np.isclose(milne(0.5), J(0.5)[0], atol=1e-3) and np.isclose(milne(2.0), J(2.0)[0], atol=1e-3)
assert 0 < 1 + Q - J(1)[0] < 0.02

ALT = ("The horizontal axis runs from minus 1 to 3. A dashed line rises from 0 at x = minus 0.71 with the slope 1. A curve starts at "
       "x = 0 at the height 0.58, a little below the line, and from x = 1 on it lies almost on the line.")


@figure("n24-whop-milne", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def picture(c):
    c.axes(-1.1, 3, 0, 3.8, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3], over=0.2)
    c.segment((-Q, 0), (3, 3 + Q), color="series2", width=1.0, dash="dashed")
    xs = 3 * np.linspace(0, 1, 121) ** 2
    c.curve([(float(x), float(v)) for x, v in zip(xs, J(xs))], color="series1", width=1.5)
    c.point((0, 1 / math.sqrt(3)), color="series1", r=2.0)
    c.point((-Q, 0), color="series2", r=2.0)
    c.label((-Q, 0), "-q", pos="below", size="footnotesize", color="series2", gap=4)
    c.label((0, 1 / math.sqrt(3)), r"J(0) = \frac{1}{\sqrt3}", pos="below right", size="footnotesize", color="series1", gap=3)
    c.label((2, 2 + Q), "x + q", pos="above left", size="footnotesize", color="series2", gap=4)
    c.label((2.2, float(J(2.2)[0])), "J(x)", pos="below right", size="footnotesize", color="series1", gap=4)
