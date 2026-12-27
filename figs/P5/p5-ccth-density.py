"""P5, Chapter 9, fig:ccth-density. The law of the information density per letter for the noise 0.11.

For t flips among n letters the density per letter is 1 + (t/n) log p + (1 - t/n) log(1 - p). Each panel has one step
for each t, with the probability of t flips as its height. The program checks the shares below the rate 0.404.
"""

import math

from mhb.figlib import FULL, figure

P, RATE = 0.11, 0.404
SIDE = math.log2((1 - P) / P)
C = 1 + P * math.log2(P) + (1 - P) * math.log2(1 - P)
assert abs(C - 0.5) < 1e-4


def law(n):
    return [math.exp(math.lgamma(n + 1) - math.lgamma(t + 1) - math.lgamma(n - t + 1) + t * math.log(P)
                     + (n - t) * math.log(1 - P)) for t in range(n + 1)]


def density(n, t):
    return 1 + math.log2(1 - P) - t / n * SIDE


LAW = {n: law(n) for n in (100, 1000)}
SHARE = {n: sum(p for t, p in enumerate(LAW[n]) if density(n, t) <= RATE) for n in LAW}
assert abs(SHARE[100] - 0.133) < 5e-4 and abs(SHARE[1000] - 0.0010) < 5e-5

ALT = ("Two panels with the density per letter from 0.15 to 0.85 on the horizontal axis and the probability on the "
       "vertical one. Left, for 100 letters: a broad hill of steps around 0.5 from about 0.25 to 0.75. A dashed line "
       "stands at 0.404, and the part to its left is shaded. Right, for 1000 letters: a narrow hill around 0.5 from "
       "about 0.4 to 0.6, which lies almost completely to the right of the dashed line.")


@figure("p5-ccth-density", size=(FULL, 2.1), panels=2, aspect="auto", alt=ALT)
def law_of_density(a, b):
    for c, n, top, marks in ((a, 100, 0.15, [0.05, 0.1]), (b, 1000, 0.05, [0.02, 0.04])):
        half = SIDE / n / 2
        steps = [(density(n, t) + s, 0.5 * LAW[n][t] / top) for t in range(n, -1, -1) for s in (-half, half)
                 if 0.15 < density(n, t) - half and density(n, t) + half < 0.85 and LAW[n][t] > 1e-6]
        left = [q for q in steps if q[0] <= RATE + half]
        c.region([(left[0][0], 0), *left, (left[-1][0], 0)], color="accent", k=0.55)
        c.axes(0.15, 0.85, 0, 0.5, xlabel="", ylabel="", xticks=[0.2, 0.35, 0.5, 0.65, 0.8],
               yticks=[0.5 * m / top for m in marks], yticklabels=[f"{m:g}" for m in marks], origin=(0.15, 0),
               over=0.03, zero="")
        c.polyline(steps, color="accent", width=0.9 if n == 100 else 0.7)
        c.segment((RATE, 0), (RATE, 0.5), color="ink", width=0.9, dash="dashed")
        c.label((RATE, 0.44), "0.404", pos="left", size="footnotesize", gap=4)
    a.caption = "$n = 100$"
    b.caption = "$n = 1000$"
