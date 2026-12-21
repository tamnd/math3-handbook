"""D4, Chapter 9, fig:jsn-bounds. The bounds of Harris and Janson around the estimated probability that G(100, p)
has no triangle, each divided by e^(-mu).

The method: the program draws 20000 graphs of G(100, p) for p = 0.003 i, i = 1, ..., 10, with the seed 2026, in the
same way as fig:jsn-opening, so the estimates are the same. The lower curve is the bound of Harris, (1 - p^3)^C(100, 3),
and the upper curve is Janson's bound e^(-mu + Delta/2), with mu = C(100, 3) p^3 and Delta = 3 (n - 3) p^2 mu; all
three are divided by e^(-mu). A bar spans two standard errors of the estimate on each side. The program checks that
each bar meets the band between the bounds, the numbers of the caption, and which estimates lie above Janson's bound.
"""

import math
import random

from mhb.figlib import WIDE, figure

N, TRIALS, SEED = 100, 20000, 2026
C3 = math.comb(N, 3)


def triangle_free(p, rng):
    adj = [0] * N
    lq = math.log1p(-p)
    v, w = 1, -1
    while v < N:
        w += 1 + int(math.log(1 - rng.random()) / lq)
        while w >= v and v < N:
            w -= v
            v += 1
        if v < N:
            if adj[v] & adj[w]:
                return False
            adj[v] |= 1 << w
            adj[w] |= 1 << v
    return True


def bounds(p):
    mu = C3 * p ** 3
    delta = 3 * (N - 3) * p * p * mu
    return mu, delta, math.exp(C3 * math.log1p(-p ** 3)), math.exp(-mu + delta / 2)


RNG = random.Random(SEED)
PS = [0.003 * i for i in range(1, 11)]
EST = [sum(triangle_free(p, RNG) for _ in range(TRIALS)) / TRIALS for p in PS]
ROWS = []
for p, q in zip(PS, EST):
    mu, delta, harris, janson = bounds(p)
    se = math.sqrt(q * (1 - q) / TRIALS)
    assert harris <= janson and harris - 2 * se <= q <= janson + 2 * se, (p, q)
    ROWS.append((p, q, se, mu, delta, harris, janson))
p, q, se, mu, delta, harris, janson = ROWS[-1]
assert (f"{q:.4f}", f"{harris:.4f}", f"{janson:.4f}", f"{delta:.2f}") == ("0.0190", "0.0127", "0.0225", "1.14")
assert f"{q / math.exp(-mu):.2f}" == "1.50" and f"{janson / math.exp(-mu):.2f}" == "1.77"
ABOVE = [r[0] for r in ROWS if r[1] > r[6]]
assert [round(x, 3) for x in ABOVE] == [0.003, 0.009, 0.018]
assert all(abs(r[1] - r[6]) <= 1.1 * r[2] for r in ROWS if r[1] > r[6])

ALT = ("Two curves against pn from 0 to 3, both divided by e to the minus mu. The lower curve, Harris's bound, stays at "
       "1. The upper curve, Janson's bound, rises from 1 to 1.77. Ten dots with error bars show the estimates divided "
       f"by e to the minus mu. They rise from 1 to {q / math.exp(-mu):.2f} and stay close to the upper curve.")


@figure("d4-jsn-bounds", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def bounds_fig(c):
    c.axes(0, 3.2, 0.9, 1.9, xlabel="pn", ylabel="", xticks=[0, 1, 2, 3], yticks=[1, 1.5], origin=(0, 0.9),
           zero="")
    xs = [x / 20 for x in range(0, 64)]
    c.curve([(x, bounds(x / N)[2] * math.exp(bounds(x / N)[0])) for x in xs], color="muted")
    c.curve([(x, bounds(x / N)[3] * math.exp(bounds(x / N)[0])) for x in xs], color="series1")
    for p, q, se, mu, delta, harris, janson in ROWS:
        s = math.exp(mu)
        c.segment((p * N, (q - 2 * se) * s), (p * N, (q + 2 * se) * s), color="ink")
        c.point((p * N, q * s), r=1.6, color="ink")
    c.text((2.35, 1.72), "Janson", pos="above left", size="footnotesize")
    c.text((2.6, 1.0), "Harris", pos="above", size="footnotesize")
