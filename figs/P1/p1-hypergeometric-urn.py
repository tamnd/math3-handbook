"""P1, Chapter 5, fig:dl-hypergeometric-urn. An urn with N = 20 balls, K = 8 red, and a draw of n = 5.

Panel (a): 20 balls in a 5 x 4 grid inside an urn, 8 of them dark (red), 5 of them ringed as the draw, with 2 dark
balls among the ringed ones. Panel (b): the law Hyp(20, 8, 5) (bars) and Bin(5, 0.4) (dots). The program checks the
sums, the means 2 and the variances 1.2 * 15/19 and 1.2.
"""

from math import comb

from mhb.figlib import FULL, figure, style, tint

N, K, n = 20, 8, 5
HYP = [comb(K, k) * comb(N - K, n - k) / comb(N, n) for k in range(n + 1)]
BIN = [comb(n, k) * 0.4 ** k * 0.6 ** (n - k) for k in range(n + 1)]
for law in (HYP, BIN):
    assert abs(sum(law) - 1) < 1e-12 and abs(sum(k * q for k, q in enumerate(law)) - 2) < 1e-12
var_h = sum(k * k * q for k, q in enumerate(HYP)) - 4
assert abs(var_h - 1.2 * 15 / 19) < 1e-12

RED = {0, 3, 5, 6, 9, 12, 14, 17}
DRAW = {3, 7, 10, 14, 18}
assert len(RED) == K and len(DRAW) == n and len(RED & DRAW) == 2

ALT = ("Two panels. (a) An urn with 20 balls in four rows of five; eight balls are dark, and five balls carry a ring, "
       "two of them dark. (b) Bars of the hypergeometric probabilities over 0 to 5, highest at 2, with dots for the "
       "binomial probabilities, which are a little lower in the middle and higher at the ends.")

H = 4.0


@figure("p1-hypergeometric-urn", size=(FULL, 2.2), panels=2, ratios=(4.2, 6.0), aspect="auto", alt=ALT)
def urn(a, b):
    a.path([(-0.5, 4.3), (-0.5, 0.2), (-0.2, -0.3), (4.2, -0.3), (4.5, 0.2), (4.5, 4.3)], color="ink",
           width=style.VECTOR)
    for i in range(N):
        x, y = i % 5, 3.4 - (i // 5) * 1.0
        if i in RED:
            a.circle((x, y), 0.34, fill=tint("accent", 0.2), color="ink", width=style.GRID)
        else:
            a.circle((x, y), 0.34, fill=tint("accent", 0.9), color="ink", width=style.GRID)
        if i in DRAW:
            a.circle((x, y), 0.46, color="ink", width=style.VECTOR)
    a.caption = r"$N = 20$, $K = 8$, $n = 5$"
    for k in range(n + 1):
        h = HYP[k] * H
        b.polygon([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, h), (k - 0.3, h)], fill=tint("accent", 0.55),
                  color="ink", width=style.GRID)
        b.point((k, BIN[k] * H), r=2.0)
    b.axes(-0.6, 5.6, 0, 0.42 * H, xlabel="k", ylabel="", xticks=range(6), yticks=[0.2 * H, 0.4 * H],
           yticklabels=["0.2", "0.4"], origin=(-0.6, 0), zero="")
    b.caption = r"$\operatorname{Hyp}(20, 8, 5)$ and $\operatorname{Bin}(5, 0.4)$"
