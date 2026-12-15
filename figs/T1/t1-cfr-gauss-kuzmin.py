"""T1, Chapter 7, fig:cfr-gauss-kuzmin. How often each partial quotient occurs, against the Gauss-Kuzmin law.

The program draws 10^4 numbers x in (0, 1) at random (fixed seed) as fractions with 60-digit denominators, takes the
partial quotients a_1, ..., a_20 of each, and counts how often each value k from 1 to 10 occurs. The law predicts the
share log_2(1 + 1/(k (k + 2))): about 41.5 percent ones, 17.0 percent twos and 9.3 percent threes.
"""

import math
import random

from mhb.figlib import FULL, figure

rng = random.Random(20261215)
D = 10 ** 60
COUNT, TOTAL = [0] * 11, 0
for _ in range(10 ** 4):
    p, q = rng.randrange(1, D), D
    p, q = q, p                      # 1/x, so that the first quotient taken is a_1
    for _ in range(20):
        a, r = divmod(p, q)
        TOTAL += 1
        if a <= 10:
            COUNT[a] += 1
        p, q = q, r
SHARE = [None] + [COUNT[k] / TOTAL for k in range(1, 11)]
LAW = [None] + [math.log2(1 + 1 / (k * (k + 2))) for k in range(1, 11)]
assert TOTAL == 200000
assert all(abs(SHARE[k] - LAW[k]) < 0.005 for k in range(1, 11))
assert abs(LAW[1] - 0.415) < 0.001 and abs(LAW[2] - 0.170) < 0.001 and abs(LAW[3] - 0.093) < 0.001

ALT = ("A bar chart over k from 1 to 10 of the share of partial quotients equal to k among 200000 partial "
       "quotients of random numbers. The bars fall from about 0.41 at k = 1 to 0.17, 0.09 and on to about 0.01 at "
       "k = 10. Orange dots for the Gauss-Kuzmin law sit on top of each bar.")


@figure("t1-cfr-gauss-kuzmin", size=(FULL, 2.2), aspect="auto", alt=ALT)
def bars(c):
    S = 10      # the heights are drawn 10 times larger, so that the axes have the same overshoot
    c.axes(0.3, 10.7, 0, 4.5, xlabel="k", ylabel="", xticks=list(range(1, 11)), yticks=[1, 2, 3, 4],
           yticklabels=["0.1", "0.2", "0.3", "0.4"], over=0.3, zero="")
    for k in range(1, 11):
        c.region([(k - 0.32, 0), (k + 0.32, 0), (k + 0.32, S * SHARE[k]), (k - 0.32, S * SHARE[k])], color="series1",
                 k=0.6, edge="series1")
        c.point((k, S * LAW[k]), color="series2", r=1.6)
    c.label((2.5, 3.0), r"\log_2\bigl(1 + \tfrac{1}{k(k+2)}\bigr)", pos="right", size="scriptsize",
            color="series2")
