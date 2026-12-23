"""N20, Chapter 2, fig:lipf-sum. A Lipschitz function with a corner at each rational number of [0, 1].

The sums of the terms 2^(-j) |x - q_j| for the first eleven rational numbers q_j, ordered by their denominators. The program
checks the constant 1, the bound 2^(-11) for the rest of the series, and the jump 2 * 2^(-k) of the derivative at q_k.
"""

import math
from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure

Q = [Fraction(0), Fraction(1)] + [Fraction(p, q) for q in range(2, 6) for p in range(1, q) if math.gcd(p, q) == 1]
assert len(Q) == 11 and Q[2:5] == [Fraction(1, 2), Fraction(1, 3), Fraction(2, 3)]


def f(x, n):
    return sum(2.0 ** -(j + 1) * abs(x - float(q)) for j, q in enumerate(Q[:n]))


def df(x, n):
    return sum(2.0 ** -(j + 1) * (1 if x > q else -1) for j, q in enumerate(Q[:n]))


xs = np.linspace(0, 1, 401)
for n in (1, 3, 11):
    vals = [f(x, n) for x in xs]
    assert max(abs(b - a) for a, b in zip(vals, vals[1:])) <= (xs[1] - xs[0]) * (1 + 1e-9)
assert math.isclose(sum(2.0 ** -j for j in range(12, 80)), 2.0 ** -11)
EPS = Fraction(1, 1000)
for k, q in enumerate(Q, 1):
    assert math.isclose(df(q + EPS, 11) - df(q - EPS, 11), 2 * 2.0 ** -k)

ALT = ("Two panels. (a) Three graphs over the interval from 0 to 1. The first is a straight line of slope one half. The second "
       "has three straight parts over it, and the third is a little higher and nearly equal to the second. (b) The derivative "
       "of the last sum, a step function that jumps upward at eleven points. The jumps are large at 0 and 1 and at one half, "
       "and small at the others.")


@figure("n20-lipf-sum", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(0, 1, 0, 0.75, xlabel="x", ylabel="", xticks=[0, 0.5, 1], xticklabels=["0", r"\frac12", "1"], yticks=[0.5],
             yticklabels=[r"\frac12"], zero="", over=0.07)
    for n, col, w in ((1, "muted", 0.9), (3, "ink", 0.9), (11, "accent", 1.4)):
        pts = sorted({0.0, 1.0} | {float(q) for q in Q[:n]})
        one.path([(x, f(x, n)) for x in pts], color=col, width=w)
    one.label((0.72, f(0.72, 1)), "1", pos="below right", size="scriptsize", color="muted", gap=2)
    one.label((0.8, f(0.8, 3)), "3", pos="below right", size="scriptsize", gap=2)
    one.label((0.6, f(0.6, 11)), "11", pos="above left", size="scriptsize", color="accent", gap=2)
    two.axes(-0.15, 1.15, -1.05, 1.05, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=["", ""], yticks=[-1, 1],
             yticklabels=["", "1"], zero="", over=0.07)
    two.label((0, -1), "-1", pos="right", size="footnotesize", gap=4)
    two.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    two.label((0.5, 0), r"\frac12", pos="below right", size="footnotesize", gap=2.6)
    cuts = [-0.15] + sorted(float(q) for q in Q) + [1.15]
    level = [df((a + b) / 2, 11) for a, b in zip(cuts, cuts[1:])]
    assert all(a < b for a, b in zip(level, level[1:]))
    for i, y in enumerate(level):
        two.segment((cuts[i], y), (cuts[i + 1], y), color="accent", width=1.4)
        if i:
            two.segment((cuts[i], level[i - 1]), (cuts[i], y), color="muted", width=0.5, dash="densely dotted")
