"""N20, Chapter 10, fig:vrfd-decay. The tilt excess at 0 against the radius for a minimal graph, a curve and three segments.

Minimal graph: u = log(cos x2 / cos x1). Curve: the graph of |x|^(3/2). For both the reflections make the matrix of the mean projection
diagonal, and the best plane is the horizontal one. The program computes the excess from the definition, checks the slopes 2 and 1
on logarithmic scales, and the value 3 for the segments.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def reach(inside, r):
    """The radius at which a ray leaves the ball, by bisection."""
    lo, hi = np.zeros_like(r), r.copy()
    for _ in range(50):
        mid = (lo + hi) / 2
        ok = inside(mid)
        lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
    return lo


def scherk(r, n=200):
    w = (np.arange(n) + 0.5) / n * 2 * math.pi
    c, s = np.cos(w), np.sin(w)
    top = reach(lambda t: t * t + np.log(np.cos(t * s) / np.cos(t * c)) ** 2 < r * r, np.full(n, float(r)))
    t = top * ((np.arange(n) + 0.5) / n)[:, None]
    g = np.tan(t * c) ** 2 + np.tan(t * s) ** 2
    return float((2 * g / np.sqrt(1 + g) * t * top).sum() / n * (2 * math.pi / n) / r ** 2)


def curve(r, n=20000):
    top = reach(lambda t: t * t + t ** 3 < r * r, np.array([float(r)]))[0]
    g = 2.25 * top * (np.arange(n) + 0.5) / n
    return float((2 * g / np.sqrt(1 + g)).sum() * 2 * top / n / r)


U = [np.array([math.cos(a), math.sin(a)]) for a in np.radians((90, 210, 330))]
Q = sum(np.outer(v, v) for v in U)
E3 = 2 * 3 - 2 * np.linalg.eigvalsh(Q)[-1]
assert math.isclose(E3, 3)
R = np.logspace(-2, 0, 41)
A, B = [np.array([f(r) for r in R]) for f in (scherk, curve)]


def rise(v, i, j):
    return math.log(v[j] / v[i]) / math.log(R[j] / R[i])


assert abs(rise(A, 0, 10) - 2) < 0.01 and abs(rise(B, 0, 10) - 1) < 0.04
assert np.all(A < 3) and np.all(B < 3)
ALT = ("A diagram with logarithmic scales. The radius goes from 0.01 to 1 and the excess from 0.0001 to 10. The line of the three "
       "segments is horizontal at the height 3. The line of the graph of the power three halves rises by less than two powers of ten, "
       "and the line of the minimal graph starts lowest and rises by almost four powers of ten.")


@figure("n20-vrfd-decay", size=(FULL * 0.8, 2.5), aspect="auto", alt=ALT)
def draw(c):
    L = np.log10
    c.axes(-2, 0, -4, 1, xlabel="r", ylabel="E", xticks=[-2, -1, 0], xticklabels=["10^{-2}", "10^{-1}", "1"],
           yticks=[-4, -3, -2, -1, 0, 1], yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1", "10"],
           origin=(-2, -4), over=0.12)
    for y in (-3, -2, -1, 0, 1):
        c.segment((-2, y), (0, y), color="light", width=0.4)
    c.path([(-2, L(3)), (0, L(3))], color="series3", width=1.3, dash="densely dashed")
    c.path(np.stack([L(R), L(B)], axis=1), color="series2", width=1.3, dash="dashed")
    c.path(np.stack([L(R), L(A)], axis=1), color="series1", width=1.3)
    c.text((-1.45, L(3)), "three segments", pos="below", color="series3", gap=3)
    c.label((-1.0, L(B[20])), r"\text{graph of } |x|^{3/2}", pos="below right", color="series2", gap=5)
    c.text((-1.0, L(A[20])), "minimal graph", pos="below right", color="series1", gap=5)
