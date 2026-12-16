"""D12, Chapter 4, fig:dst-probes. The expected number of probes of an unsuccessful search against the load factor.

The curves are 1 + alpha for chaining (the slot and the keys of its chain), 1/(1 - alpha) for uniform hashing
(thm:dst-open-addressing) and (1 + 1/(1 - alpha)^2)/2 for linear probing, the formula of Knuth (knuth1998, Section
6.4). The points are simulations in a table of m = 4093 slots (a prime), with random hash values: for each load factor
0.1, 0.2, ..., 0.8, the program fills the table to the load factor, 20 times, and makes 2000 unsuccessful searches each
time, with linear probing and with double hashing. The method: the program checks that each mean lies within 10
percent of the curve of linear probing or of uniform hashing, for double hashing, and that at alpha = 0.8 linear
probing needs more than twice the probes of double hashing.
"""

import random

from mhb.figlib import FULL, figure, style

M = 4093
ALPHAS = [0.1 * k for k in range(1, 9)]
rnd = random.Random(4)


def simulate(alpha, double):
    total, count = 0, 0
    for _ in range(20):
        full = [False] * M
        for _ in range(int(alpha * M)):
            s, step = rnd.randrange(M), 1 + rnd.randrange(M - 1) if double else 1
            while full[s]:
                s = (s + step) % M
            full[s] = True
        for _ in range(2000):
            s, step = rnd.randrange(M), 1 + rnd.randrange(M - 1) if double else 1
            n = 1
            while full[s]:
                s, n = (s + step) % M, n + 1
            total, count = total + n, count + 1
    return total / count


def lin(a):
    return (1 + 1 / (1 - a) ** 2) / 2


def uni(a):
    return 1 / (1 - a)


LP = [simulate(a, False) for a in ALPHAS]
DH = [simulate(a, True) for a in ALPHAS]
for a, x, y in zip(ALPHAS, LP, DH):
    assert abs(x / lin(a) - 1) < 0.1, (a, x)
    assert abs(y / uni(a) - 1) < 0.1, (a, y)
assert LP[-1] > 2 * DH[-1]

ALT = ("A plot of the expected number of probes of an unsuccessful search, from 0 to 14, against the load factor "
       "alpha from 0 to 1. The line 1 + alpha of chaining rises slowly to 2. The curve 1/(1 - alpha) of uniform "
       "hashing reaches 5 at alpha = 0.8, with the hollow points of double hashing on it. The curve of linear "
       "probing rises much faster, to 13 at alpha = 0.8, with the dots of the simulation on it.")

YS = 0.25  # one probe is 0.25 units high


@figure("d12-dst-probes", size=(FULL * 0.8, 2.6), aspect="auto", alt=ALT)
def probes(c):
    c.axes(0, 1.0, 0, 14 * YS, xlabel=r"\alpha", ylabel="", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"], yticks=[k * YS for k in (0, 2, 4, 6, 8, 10, 12, 14)],
           yticklabels=["0", "2", "4", "6", "8", "10", "12", "14"], grid=True, over=0.08)
    xs = [k / 200 for k in range(0, 200)]
    c.curve([(a, (1 + a) * YS) for a in xs], color="ink", width=style.CTRL, dash="dashed")
    c.curve([(a, uni(a) * YS) for a in xs if uni(a) <= 14], color="ink", width=style.CTRL)
    c.curve([(a, lin(a) * YS) for a in xs if lin(a) <= 14], color="accent")
    for a, x, y in zip(ALPHAS, LP, DH):
        c.point((a, x * YS), color="accent", r=1.7)
        c.point((a, y * YS), color="ink", hollow=True, r=1.9)
    c.label((0.97, 2.0 * YS), r"\text{chaining}", pos="above left", size="footnotesize", gap=2)
    c.label((0.93, uni(0.9) * YS), r"\text{uniform hashing}", pos="right", size="footnotesize", gap=4)
    c.label((0.775, 12 * YS), r"\text{linear probing}", pos="left", size="footnotesize", gap=4)
    c.label((0, 14.6 * YS), r"\text{probes}", pos="right", size="footnotesize", gap=3)
