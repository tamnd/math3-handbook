"""P5, Chapter 4, fig:aepr-speed. The bits for each letter in the least set with the probability 0.99.

The points are exact: the program adds whole numbers of words, the most likely ones first. The curve is the entropy
plus the correction of the order 1/sqrt(n). The program checks the four values of the table of the text.
"""

import math
from statistics import NormalDist

from mhb.figlib import FULL, figure

A, ERROR = 0.1, 100                 # the chance of a one, and 1/delta
STEP = math.log2((1 - A) / A)
H = -A * math.log2(A) - (1 - A) * math.log2(1 - A)
V = A * (1 - A) * STEP**2
Q = NormalDist().inv_cdf(1 - 1 / ERROR)


def least(n):
    """The logarithm of the least number of words with the probability 1 - 1/ERROR, exact up to the logarithm."""
    need, size = 10**n * (ERROR - 1), 0          # in units of 1/(ERROR * 10^n)
    for k in range(n + 1):
        words, one = math.comb(n, k), 9**(n - k) * ERROR
        if words * one >= need:
            return math.log2(size + -(-need // one))
        need -= words * one
        size += words


def second(n):
    return H + math.sqrt(V / n) * Q


for n, want in ((100, 62.86), (500, 277.01), (1000, 531.54), (2000, 1029.19)):
    assert abs(least(n) - want) < 6e-3
NS = [50, 75, 100, 150, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1200, 1400, 1600, 1800, 2000]
EXACT = [(n, least(n) / n) for n in NS]
assert all(H < y < second(n) for n, y in EXACT)

ALT = ("A graph over the axis from n = 50 to n = 2000. A solid curve falls from about 0.78 at the left to about 0.52 "
       "at the right. Eighteen points lie below the curve and come closer to it, from about 0.67 at the left to "
       "0.515 at the right. A dashed horizontal line lies below them at 0.469.")


@figure("p5-aepr-speed", size=(FULL, 2.4), aspect="auto", alt=ALT)
def speed(c):
    c.axes(0, 2080, 0.4, 0.8, xlabel="n", ylabel="", xticks=[500, 1000, 1500, 2000], yticks=[0.469, 0.6, 0.7],
           origin=(0, 0.4), over=0.015, zero="")
    c.segment((0, H), (2000, H), color="ink", width=0.8, dash="dashed")
    c.curve([(n, second(n)) for n in range(50, 2001, 5)], color="accent", width=1.0)
    for p in EXACT:
        c.point(p, color="ink", r=1.5)
