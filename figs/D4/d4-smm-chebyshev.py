"""D4, Chapter 3, fig:smm-chebyshev. Bounds on the probability of no K_4 in G(100, p), against c = p 100^(2/3).

The method: for X the number of copies of K_4 in G(100, p), the program computes the mean C(100, 4) p^6 and the
second moment exactly, by a sum over the size s = 0, ..., 4 of the common part of two 4-sets. It draws three curves
at 61 values of c from 1 to 4: the lower bound 1 - E X of the first moment, the bound Var X / (E X)^2 of
thm:smm-second-moment and the bound Var X / E X^2 of thm:smm-paley-zygmund with theta = 0, each cut to [0, 1]. The
dots are Python's random.Random(4): 400 graphs for each c = 1.5, 2, ..., 4, and the fraction with no K_4. The program
checks that the second bound is below the first, and that each dot lies between the bounds up to 0.05.
"""

import math
import random

from mhb.figlib import WIDE, figure

N = 100


def moments(c):
    p = c * N ** (-2 / 3)
    pairs = [math.comb(N, 4) * math.comb(4, s) * math.comb(N - 4, 4 - s) * p ** (12 - math.comb(s, 2))
             for s in range(5)]
    mean = math.comb(N, 4) * p ** 6
    return mean, sum(pairs) - mean ** 2, sum(pairs)


CS = [1 + 3 * i / 60 for i in range(61)]
FIRST, CHEB, PZ = [], [], []
for c in CS:
    m, v, s = moments(c)
    FIRST.append((c, max(0.0, 1 - m)))
    CHEB.append((c, min(1.0, v / m ** 2)))
    PZ.append((c, min(1.0, v / s)))
    assert v / s <= v / m ** 2
assert abs(moments(2)[1] / moments(2)[0] ** 2 - 0.589) < 0.001 and abs(moments(4)[1] / moments(4)[0] ** 2 - 0.052) < 0.001
assert CHEB[15][1] == 1 > CHEB[16][1] and abs(PZ[0][1] - 0.964) < 0.001 and FIRST[14][1] > 0 == FIRST[15][1]

rng = random.Random(4)


def gnp(p):
    adj = [0] * N
    for u in range(N):
        for v in range(u + 1, N):
            if rng.random() < p:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
    return adj


def has_k4(adj):
    for u in range(N):
        a = adj[u] >> (u + 1) << (u + 1)
        while a:
            v = (a & -a).bit_length() - 1
            a &= a - 1
            c = adj[u] & adj[v] >> (v + 1) << (v + 1)
            while c:
                w = (c & -c).bit_length() - 1
                c &= c - 1
                if c & adj[w]:
                    return True
    return False


DOTS = []
for c in (1.5, 2, 2.5, 3, 3.5, 4):
    p = c * N ** (-2 / 3)
    zero = sum(not has_k4(gnp(p)) for _ in range(400)) / 400
    m, v, s = moments(c)
    assert max(0, 1 - m) - 0.05 <= zero <= min(1, v / s) + 0.05
    DOTS.append((c, zero))

ALT = ("A plot against c from 1 to 4 of bounds on the probability that G(100, p) with p = c times 100^(-2/3) has no "
       "K_4. The first moment lower bound 1 - E X falls from 0.96 at c = 1 to 0 near c = 1.7. The upper bound "
       "Var X / (E X)^2 is 1 up to about c = 1.8 and falls to 0.05 at c = 4. The upper bound Var X / E X^2 starts at 0.96 "
       "and lies below it. Six dots from 400 samples each, at c = 1.5 to 4, are %s." % ", ".join(
           "%.2f" % z for _, z in DOTS))


@figure("d4-smm-chebyshev", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def chebyshev(c):
    c.axes(1, 4.2, 0, 1, xlabel="c", ylabel=r"\mathbb{P}(X = 0)", xticks=[1, 2, 3, 4], yticks=[0.5, 1],
           origin=(1, 0), zero="")
    c.curve(FIRST, color="series1", dash="dotted")
    c.curve(CHEB, color="series2")
    c.curve(PZ, color="series3", dash="dashed")
    keys = [("series1", "dotted", r"1 - \mathbb{E} X"), ("series2", None, r"\operatorname{Var} X / (\mathbb{E} X)^2"),
            ("series3", "dashed", r"\operatorname{Var} X / \mathbb{E} X^2")]
    for i, (col, dash, text) in enumerate(keys):
        y = 0.95 - 0.13 * i
        if dash:
            c.curve([(2.9, y), (3.15, y)], color=col, dash=dash)
        else:
            c.curve([(2.9, y), (3.15, y)], color=col)
        c.label((3.15, y), text, pos="right", size="footnotesize", color=col)
    for d in DOTS:
        c.point(d, r=1.8)
