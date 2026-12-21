"""N8, Chapter 2, fig:fejr-good-kernel. Landau's kernels on the circle and their mass outside a band.

V_n(t) = kappa_n cos^{2n}(t/2), with kappa_n chosen so that V_n has mean 1. The mean of cos^{2n}(t/2) over the circle
is C(2n, n)/4^n, so kappa_n = 4^n / C(2n, n): 4.06, 7.98 and 15.88 for n = 5, 20 and 80, below pi sqrt(n) as in
ex:fejr-landau-kernel. The mass (1/2 pi) int_{delta <= |t| <= pi} V_n is computed by a midpoint rule; it decreases to
0 for delta = 0.5 and 0.25, and is larger for the smaller delta.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def kappa(n):
    return 4 ** n / math.comb(2 * n, n)


def V(n, t):
    return kappa(n) * math.cos(t / 2) ** (2 * n)


M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]
for n, want in ((5, 4.06), (20, 7.98), (80, 15.88)):
    assert round(kappa(n), 2) == want and kappa(n) < PI * math.sqrt(n)
    assert abs(sum(V(n, t) for t in MID) / M - 1) < 1e-9


def mass(n, d):
    return sum(V(n, t) for t in MID if abs(t) >= d) / M


NS = list(range(0, 61, 2))
OUT = {d: [mass(n, d) for n in NS] for d in (0.5, 0.25)}
for d in (0.5, 0.25):
    assert all(a > b for a, b in zip(OUT[d], OUT[d][1:])) and OUT[d][-1] < (0.05 if d == 0.5 else 0.6)
assert all(a < b for a, b in zip(OUT[0.5][1:], OUT[0.25][1:]))

ALT = ("Two panels. Left: three bell shaped kernels on the circle, V_5, V_20 and V_80, with peaks 4.06, 7.98 and "
       "15.88 at 0, each narrower than the last; a shaded band marks |t| < 0.5. Right: the mass of V_n outside the "
       "band, for delta = 0.5 and delta = 0.25 and n up to 60; both curves fall toward 0, the one for 0.25 "
       "more slowly.")


@figure("n8-fejr-good-kernel", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def good(left, right):
    left.axes(-PI - 0.1, PI + 0.3, 0, 17, xlabel="t", ylabel="", xticks=[-PI, PI], xticklabels=[r"-\pi", r"\pi"],
              yticks=[4.06, 7.98, 15.88], yticklabels=["4.06", "7.98", "15.88"], over=0.8)
    left.region([(-0.5, 0), (0.5, 0), (0.5, 17), (-0.5, 17)], color="muted", k=0.88)
    for n, col, dash in ((5, "series1", "solid"), (20, "series2", "dashed"), (80, "series3", "dotted")):
        left.function(lambda t, n=n: V(n, t), -PI, PI, n=800, color=col, width=0.9, dash=dash)
    left.label((1.3, V(5, 1.3)), "V_5", pos="above right", size="scriptsize", color="series1", gap=2)
    left.label((0.55, V(20, 0.55)), "V_{20}", pos="right", size="scriptsize", color="series2", gap=3)
    left.label((0.25, V(80, 0.25)), "V_{80}", pos="right", size="scriptsize", color="series3", gap=4)
    left.caption = "$V_5$, $V_{20}$, $V_{80}$"
    right.axes(0, 63, 0, 1.08, xlabel="n", ylabel="", xticks=[20, 40, 60], yticks=[0.5, 1], over=2.5)
    for d, col, dash in ((0.5, "series1", "solid"), (0.25, "series2", "dashed")):
        right.curve(list(zip(NS, OUT[d])), color=col, width=0.9, dash=dash)
    right.label((30, OUT[0.5][15]), r"\delta = 0.5", pos="below left", size="scriptsize", color="series1", gap=2)
    right.label((40, OUT[0.25][20]), r"\delta = 0.25", pos="above right", size="scriptsize", color="series2", gap=2)
    right.caption = r"the mass outside $|t| < \delta$"
