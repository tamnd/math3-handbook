"""P5, Chapter 6, fig:lziv-binomial. The number K of ones in n flips: its law for two values of n, and its entropy.

The program checks the two heights of the hills, their spreads, and the entropy of K against the bound
(1/2) log(2 pi e (n/4 + 1/12)) for a fair coin.
"""

import math

from mhb.figlib import FULL, figure

P, N, SPAN = 0.3, (25, 100), 16


def law(n, p):
    return [math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p)
                     + (n - k) * math.log(1 - p)) for k in range(n + 1)]


def entropy(w):
    return -sum(v * math.log2(v) for v in w if v > 0)


HILLS = {n: [(k - P * n, w) for k, w in enumerate(law(n, P)) if w > 5e-4] for n in N}
HEIGHTS = [max(w for _, w in HILLS[n]) for n in N]
assert all(abs(x) < SPAN for n in N for x, _ in HILLS[n])
assert abs(HEIGHTS[0] - 0.171) < 1e-3 and abs(HEIGHTS[1] - 0.087) < 1e-3
assert abs(entropy(law(100, P)) - entropy(law(25, P)) - 1) < 0.01

NS = [1, 2, 3, 4, 6, 8, 11, 15, *range(20, 201, 5)]
COUNT = [(n, entropy(law(n, 0.5))) for n in NS]
FLAT = [(n, math.log2(n + 1)) for n in [0, 0.5, *NS]]
for n, h in COUNT:
    assert h <= 0.5 * math.log2(2 * math.pi * math.e * (n / 4 + 1 / 12)) < h + 0.26
assert abs(COUNT[-1][1] - 4.87) < 5e-3 and abs(FLAT[-1][1] - 7.65) < 5e-3

ALT = ("Two panels. Left: two hills of marks around 0. The circles for n = 25 reach the height 0.17 and are close to "
       "0 outside of the numbers from -7 to 7. The points for n = 100 reach 0.087 and spread from -14 to 15. Right: "
       "two curves that rise from 0 and get flatter. At n = 200 the upper one has the height 7.65 and the lower one "
       "4.87.")


@figure("p5-lziv-binomial", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def count(a, b):
    a.axes(-SPAN, SPAN, 0, 0.19, xlabel="", ylabel="", xticks=[-15, -10, -5, 5, 10, 15], yticks=[0.1],
           origin=(-SPAN, 0), over=0.008, zero="")
    a.tick((0, 0), (0, 1))
    a.label((0, 0), "0", pos="below", size="footnotesize", gap=2.6)
    a.tick((-SPAN, 0.17), (1, 0))
    a.label((-SPAN, 0.17), "0.17", pos="left", size="footnotesize", gap=2.6)
    for p in HILLS[100]:
        a.point(p, color="accent", r=1.5)
    for p in HILLS[25]:
        a.point(p, color="ink", hollow=True, r=1.5)
    b.axes(0, 200, 0, 8, xlabel="n", ylabel="", xticks=[100, 200], yticks=[2, 4, 6, 8], over=0.3)
    b.curve(FLAT, color="ink", width=0.9)
    b.curve([(0, 0.0), *COUNT])
    b.label((120, math.log2(121)), r"\log(n + 1)", pos="above", size="footnotesize", gap=5)
    b.label((120, 4.5), "H(K)", pos="below", color="accent", size="footnotesize", gap=6)
    a.caption = "$k - 0.3 n$"
    b.caption = "bits"
