"""N6, Chapter 12, fig:rmk-urysohn. A compact set K inside an open set U of the line, and a function f with K < f < U.

Here K = [0, 1] u [2, 2.5] and U = (-0.5, 1.4) u (1.7, 3.2). The function is the formula of the Urysohn lemma in a
metric space, f(x) = d(x, R - V)/(d(x, R - V) + d(x, K)), with the open set V = (-0.3, 1.25) u (1.85, 2.9) between K
and U. Then f = 1 on K and f = 0 outside V, so the support of f is the closure [-0.3, 1.25] u [1.85, 2.9] of V, a
compact set inside U. The figure shades U, draws K as thick segments on the x-axis, and draws the graph of f.

The program checks that 0 <= f <= 1, that f = 1 on K, that f = 0 outside V, and that the closure of V lies in U.
"""

import numpy as np

from mhb.figlib import FULL, figure

K = [(0.0, 1.0), (2.0, 2.5)]
U = [(-0.5, 1.4), (1.7, 3.2)]
V = [(-0.3, 1.25), (1.85, 2.9)]


def dist(x, ivs):
    return min(0.0 if a <= x <= b else min(abs(x - a), abs(x - b)) for a, b in ivs)


def dist_out(x, ivs):
    for a, b in ivs:
        if a < x < b:
            return min(x - a, b - x)
    return 0.0


def f(x):
    p, q = dist_out(x, V), dist(x, K)
    return p / (p + q)


XS = np.linspace(-1, 3.6, 1841)
FS = [f(x) for x in XS]
assert all(0 <= y <= 1 for y in FS)
assert all(abs(f(x) - 1) < 1e-15 for a, b in K for x in np.linspace(a, b, 50))
assert all(f(x) == 0 for x in XS if not any(a < x < b for a, b in V))
assert all(any(c < a and b < d for c, d in U) for a, b in V)

ALT = ("A function on the line drawn over a shaded open set U made of two intervals. The function equals 1 on two "
       "thick segments that form the compact set K. It falls to 0 before the ends of each interval of U and stays "
       "0 outside them.")


@figure("n6-rmk-urysohn", size=(FULL, 1.5), aspect="auto", alt=ALT)
def urysohn(a):
    a.axes(-1, 3.6, 0, 1.15, xlabel="x", ylabel="", xticks=[0, 1, 2, 3], yticks=[1], over=0.15, origin=(-1, 0))
    for lo, hi in U:
        a.region([(lo, 0), (hi, 0), (hi, 1.15), (lo, 1.15)], color="accent")
    a.label((0.45, 1.15), "U", pos="above", size="footnotesize")
    a.label((2.45, 1.15), "U", pos="above", size="footnotesize")
    for lo, hi in K:
        a.segment((lo, 0), (hi, 0), color="accent", width=2.4)
    a.label((0.5, 0), "K", pos="above", size="footnotesize")
    a.label((2.25, 0), "K", pos="above", size="footnotesize")
    a.path(list(zip(XS, FS)), color="ink", width=1.0)
    a.label((1.3, 0.55), "f", pos="right", size="footnotesize")
