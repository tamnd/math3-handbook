"""P3, Chapter 5, fig:wconv-levy-distance. The Levy distance as the largest square between two graphs.

Panel (a): F = Phi and G = Phi(x - 1), the normal law shifted by 1. The Levy distance L is found by bisection on
the size e of the square, with the condition F(x - e) - e <= G(x) <= F(x + e) + e on a grid. The square of side L
sits between the graphs where the condition is tight, at x = (1 + L) / 2. Panel (b): F = Phi and G the
distribution function of a standardized binomial count with n = 10 and p = 0.3, with the band
F(x - L) - L and F(x + L) + L drawn dashed. The program checks L = 0.2808 for the shift and L = 0.1070 for the
binomial law, the values that the Go package prints.
"""

import math

from mhb.figlib import FULL, figure


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def levy(F, G, xs):
    lo, hi = 0.0, 1.0
    for _ in range(50):
        e = (lo + hi) / 2
        if all(F(x - e) - e <= G(x) <= F(x + e) + e for x in xs):
            hi = e
        else:
            lo = e
    return hi


def shift(x):
    return Phi(x - 1)


N, P = 10, 0.3
MU, SD = N * P, math.sqrt(N * P * (1 - P))
ATOMS = [((k - MU) / SD, math.comb(N, k) * P ** k * (1 - P) ** (N - k)) for k in range(N + 1)]


def binom(x):
    return sum(q for a, q in ATOMS if a <= x)


L1 = levy(Phi, shift, [-8 + 16 * i / 8000 for i in range(8001)])
L2 = levy(Phi, binom, [a + d for a, _ in ATOMS for d in (-1e-9, 0)])
assert abs(L1 - 0.2808) < 5e-4 and abs(L2 - 0.1070) < 5e-4
X1 = (1 + L1) / 2

ALT = ("Two panels of distribution functions over -3 to 4. (a) Two S-shaped curves, one shifted right by 1, with a "
       "small shaded box, about 0.28 wide and 0.28 high in the units of the axes, that fits between them near the "
       "middle. (b) An S-shaped curve with two dashed copies above and below it, and a staircase that stays between "
       "the dashed copies.")


@figure("p3-wconv-levy-distance", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def levy_distance(a, b):
    for cv in (a, b):
        cv.axes(-3, 4, 0, 1, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[0.5, 1], origin=(-3, 0), over=0.5)
    a.function(Phi, -3, 4, n=300, color="series1", width=0.8)
    a.function(shift, -3, 4, n=300, color="series2", width=0.8)
    y = shift(X1)
    sq = [(X1 - L1, y), (X1, y), (X1, y + L1), (X1 - L1, y + L1)]
    a.region(sq, color="series2", k=0.6)
    a.path(sq, color="ink", width=0.5, closed=True)
    a.label((X1, y), rf"L = {L1:.3f}", pos="right", size="footnotesize")
    a.caption = r"$N(0,1)$ and $N(1,1)$"
    b.function(lambda x: max(Phi(x - L2) - L2, 0), -3, 4, n=300, color="series1", width=0.5, dash="dashed")
    b.function(lambda x: min(Phi(x + L2) + L2, 1), -3, 4, n=300, color="series1", width=0.5, dash="dashed")
    pts, c = [(-3, 0)], 0.0
    for x, q in ATOMS:
        if x > 4:
            break
        pts += [(x, c)]
        c += q
        pts += [(x, c)]
    pts.append((4, c))
    b.path(pts, color="series2", width=0.8)
    b.caption = rf"binomial, $n = 10$: $L = {L2:.3f}$"
