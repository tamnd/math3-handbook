"""P1, Chapter 5, fig:dl-poisson-limit. Bin(n, 2/n) approaches Poisson(2).

Panel (a): Poisson(2) as bars for k = 0, ..., 7, with the binomial probabilities for n = 10 (hollow dots) and n = 50
(filled dots). Panel (b): the distance d_n = (1/2) sum_k |Bin(n, 2/n)(k) - Poisson(2)(k)| for n from 5 to 1000, on
logarithmic scales, with the line 0.5/n for comparison. The program checks d_10, d_50 and d_500.
"""

import math
from math import comb

from mhb.figlib import FULL, figure, style, tint

LAM = 2.0


def poisson(k):
    return math.exp(-LAM - math.lgamma(k + 1) + k * math.log(LAM))


def binom(n, k):
    p = LAM / n
    return comb(n, k) * p ** k * (1 - p) ** (n - k) if k <= n else 0.0


def dist(n):
    s = sum(abs(binom(n, k) - poisson(k)) for k in range(n + 1))
    tail = 1 - sum(poisson(k) for k in range(n + 1))
    return 0.5 * (s + tail)


assert abs(dist(10) - 0.0522) < 1e-4 and abs(dist(50) - 0.00927) < 1e-5 and abs(dist(500) - 0.0009) < 5e-5

NS = [5, 7, 10, 15, 20, 30, 50, 70, 100, 150, 200, 300, 500, 700, 1000]
D = [dist(n) for n in NS]

ALT = ("Two panels. (a) Bars of the Poisson(2) probabilities over 0 to 7, highest at 1 and 2, with hollow dots for "
       "n = 10 that miss the bars a little and filled dots for n = 50 that nearly sit on them. (b) On log scales, "
       "the distance falls along a straight line of slope minus one as n grows from 5 to 1000.")

H = 6.0


@figure("p1-poisson-limit", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def limit(a, b):
    for k in range(8):
        h = poisson(k) * H
        a.polygon([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, h), (k - 0.3, h)], fill=tint("accent", 0.55),
                  color="ink", width=style.GRID)
        a.point((k, binom(10, k) * H), hollow=True, r=1.9)
        a.point((k, binom(50, k) * H), r=1.4)
    a.axes(-0.6, 7.6, 0, 0.32 * H, xlabel="k", ylabel="", xticks=range(8), yticks=[0.1 * H, 0.2 * H, 0.3 * H],
           yticklabels=["0.1", "0.2", "0.3"], origin=(-0.6, 0), zero="")
    a.text((5.2, 0.27 * H), r"$\circ$ $n = 10$, $\bullet$ $n = 50$", size="scriptsize")
    a.caption = r"$\operatorname{Poisson}(2)$ and $\operatorname{Bin}(n, 2/n)$"
    pts = [(math.log10(n), math.log10(d)) for n, d in zip(NS, D)]
    b.polyline(pts, color="accent", width=style.CURVE)
    for pt in pts:
        b.point(pt, color="accent", r=1.3)
    b.segment((0.6, math.log10(0.5 / 4)), (3.0, math.log10(0.5 / 1000)), color="muted", width=style.GRID,
              dash="dashed")
    b.label((1.4, math.log10(0.5 / 25)), r"\tfrac{0.5}{n}", pos="below left", size="scriptsize", color="muted")
    b.axes(0.6, 3.0, -3.5, -0.8, xlabel="n", ylabel="", xticks=[1, 2, 3], xticklabels=["10", "100", "1000"],
           yticks=[-3, -2, -1], yticklabels=["0.001", "0.01", "0.1"], origin=(0.6, -3.5), zero="")
    b.caption = r"the distance $d_n$"
