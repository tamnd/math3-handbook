"""D4, Chapter 9, fig:jsn-opening. The probability that G(100, p) has no triangle, against x = pn, with e^(-mu).

The method: for p = 0.003 i, i = 1, ..., 10, the program draws 20000 graphs of G(100, p) from a generator with the
seed 2026. It draws the edges by geometric skips over the pairs, as alg:gnp-sample does, and stops a graph at the
first edge whose two ends have a common neighbor. The dots are the fractions of graphs with no triangle, and the
curve is e^(-mu) with mu = C(100, 3) p^3. The program checks each estimate against the bounds of Harris and Janson
within three standard errors, and the numbers of the caption.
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


RNG = random.Random(SEED)
PS = [0.003 * i for i in range(1, 11)]
EST = [sum(triangle_free(p, RNG) for _ in range(TRIALS)) / TRIALS for p in PS]
for p, q in zip(PS, EST):
    mu = C3 * p ** 3
    delta = 3 * (N - 3) * p * p * mu
    harris = math.exp(C3 * math.log1p(-p ** 3))
    se = math.sqrt(q * (1 - q) / TRIALS)
    assert harris - 3 * se <= q <= math.exp(-mu + delta / 2) + 3 * se, (p, q)
MU_LAST = C3 * 0.03 ** 3
assert f"{EST[-1]:.4f}" == "0.0190" and f"{math.exp(-MU_LAST):.4f}" == "0.0127" and f"{MU_LAST:.2f}" == "4.37"
assert f"{EST[4]:.4f}" == "0.5894" and f"{math.exp(-C3 * 0.015 ** 3):.4f}" == "0.5794"
assert all(q > math.exp(-C3 * p ** 3) for p, q in zip(PS[2:], EST[2:]))

ALT = ("A decreasing curve from 1 at x = 0 to about 0.01 at x = 3, the function e to the minus mu, with ten dots for "
       "the estimated probability of no triangle in G(100, p) at x = pn = 0.3, 0.6, up to 3. The dots sit on the curve "
       f"for small x and above it for large x: at x = 1.5 the dot is at {EST[4]:.4f} and the curve at 0.5794, and at "
       f"x = 3 the dot is at {EST[-1]:.4f} and the curve at 0.0127.")


@figure("d4-jsn-opening", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 3.2, 0, 1.05, xlabel="pn", ylabel="", xticks=[0, 1, 2, 3], yticks=[0.5, 1])
    pts = [(x / 20, math.exp(-C3 * (x / 2000) ** 3)) for x in range(0, 65)]
    c.curve(pts, color="series1")
    for p, q in zip(PS, EST):
        c.point((p * N, q), r=1.8, color="ink")
    c.label((2.0, math.exp(-C3 * 0.02 ** 3)), r"e^{-\mu}", pos="below left", size="footnotesize")
