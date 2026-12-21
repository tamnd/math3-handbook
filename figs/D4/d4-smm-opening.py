"""D4, Chapter 3, fig:smm-opening. The number of copies of K_4 in G(100, p) near p = n^(-2/3).

The method: for c = 2 and c = 3 the program draws 1000 graphs G(100, p) with p = c 100^(-2/3) from Python's
random.Random(3), and counts the copies of K_4 in each with the method of alg:smm-count-k4. It plots the fraction of
graphs with each count, and marks the mean C(100, 4) p^6, which is 2.51 for c = 2 and 28.59 for c = 3. The program
checks the two means, that each sample mean is within 10% of its mean, and that more graphs have no K_4 for c = 2
than for c = 3, where the counts lie around the mean.
"""

import math
import random

from mhb.figlib import FULL, figure

N, SAMPLES = 100, 1000
rng = random.Random(3)


def gnp(p):
    adj = [0] * N
    for u in range(N):
        for v in range(u + 1, N):
            if rng.random() < p:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
    return adj


def k4(adj):
    total = 0
    for u in range(N):
        a = adj[u] >> (u + 1) << (u + 1)
        while a:
            v = (a & -a).bit_length() - 1
            a &= a - 1
            c = adj[u] & adj[v] >> (v + 1) << (v + 1)
            while c:
                w = (c & -c).bit_length() - 1
                c &= c - 1
                total += bin(c & adj[w]).count("1")
    return total


LAW = {}
for c in (2, 3):
    p = c * N ** (-2 / 3)
    mean = math.comb(N, 4) * p ** 6
    xs = [k4(gnp(p)) for _ in range(SAMPLES)]
    assert abs(sum(xs) / SAMPLES - mean) < 0.1 * mean
    LAW[c] = (mean, xs)
assert round(LAW[2][0], 2) == 2.51 and round(LAW[3][0], 2) == 28.59
ZERO = {c: sum(x == 0 for x in LAW[c][1]) / SAMPLES for c in LAW}
assert ZERO[2] > 0.05 and ZERO[3] == 0
FRAC2 = [sum(x == k for x in LAW[2][1]) / SAMPLES for k in range(13)]
BINS3 = [sum(5 * k <= x < 5 * k + 5 for x in LAW[3][1]) / SAMPLES for k in range(16)]
assert max(LAW[2][1]) < 20 and max(LAW[3][1]) < 80 and max(FRAC2) < 0.3 and max(BINS3) < 0.3

ALT = ("Two histograms of the number of copies of K_4 in 1000 random graphs on 100 vertices. (a) For p = 2 times "
       "100^(-2/3), the bars fall from about 0.25 at counts 1 and 2 to almost 0 at 10, with a bar of about %.2f at "
       "0, and a dashed line at the mean 2.51. (b) For p = 3 times 100^(-2/3), counts in bins of width 5 form a hump "
       "around the dashed mean 28.59, and no graph has count 0." % ZERO[2])


@figure("d4-smm-opening", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 13, 0, 7.5, xlabel="X", ylabel="", xticks=[0.5, 5.5, 10.5], xticklabels=["0", "5", "10"],
           yticks=[2.5, 5], yticklabels=["0.1", "0.2"], over=0.5)
    for k, f in enumerate(FRAC2):
        if f > 0:
            a.region([(k + 0.1, 0), (k + 0.9, 0), (k + 0.9, 25 * f), (k + 0.1, 25 * f)], color="series1",
                     edge="series1", width=0.5)
    m = LAW[2][0] + 0.5
    a.segment((m, 0), (m, 7.6), color="series2", dash="dashed", width=0.8)
    a.label((m, 7.6), r"\mathbb{E} X = 2.51", pos="right", size="footnotesize")
    a.caption = r"$p = 2 \cdot 100^{-2/3}$"
    b.axes(0, 16, 0, 7.5, xlabel="X", ylabel="", xticks=[0, 4, 8, 12, 16], xticklabels=["0", "20", "40", "60", "80"],
           yticks=[2.5, 5], yticklabels=["0.1", "0.2"], over=0.5)
    for k, f in enumerate(BINS3):
        if f > 0:
            b.region([(k, 0), (k + 1, 0), (k + 1, 25 * f), (k, 25 * f)], color="series1", edge="series1", width=0.5)
    m = LAW[3][0] / 5
    b.segment((m, 0), (m, 7.6), color="series2", dash="dashed", width=0.8)
    b.label((m, 7.6), r"\mathbb{E} X = 28.59", pos="right", size="footnotesize")
    b.caption = r"$p = 3 \cdot 100^{-2/3}$, bins of width 5"
