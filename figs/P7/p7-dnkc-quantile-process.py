"""P7, Chapter 7, fig:dnkc-quantile-process. The quantile process of 200 values from N(0, 1) between 0.1 and 0.9, its linear
term, and 1.96 standard deviations of the limit. The program checks that the two processes are close.
"""

import math
from statistics import NormalDist

import numpy as np

from mhb.figlib import WIDE, figure

N, A, B = 200, 0.1, 0.9
LAW = NormalDist()
X = np.sort(np.random.default_rng(21).standard_normal(N))


def quantile(u):
    """The least data point with a share of at least u below or at it."""
    return float(X[math.ceil(u * N - 1e-9) - 1])


def process(u):
    return math.sqrt(N) * (quantile(u) - LAW.inv_cdf(u))


def linear(u):
    q = LAW.inv_cdf(u)
    share = np.searchsorted(X, q, side="right") / N
    return -math.sqrt(N) * (float(share) - u) / LAW.pdf(q)


def deviation(u):
    return math.sqrt(u * (1 - u)) / LAW.pdf(LAW.inv_cdf(u))


STEPS = []
for i in range(round(A * N), round(B * N)):
    left, right = i / N, (i + 1) / N
    STEPS += [(left, process(left + 1e-7)), ((left + right) / 2, process((left + right) / 2)), (right, process(right))]
US = [A + (B - A) * i / 640 for i in range(641)]
LINE = [(u, linear(u)) for u in US]
GAP = max(abs(process(u) - linear(u)) for u in US)
assert 0.2 < GAP < 1.5
EDGE = 3.8
assert all(abs(z) < EDGE for _, z in STEPS + LINE)
assert abs(deviation(0.5) - math.sqrt(math.pi / 2)) < 1e-9 and 1.96 * deviation(A) < EDGE

ALT = ("A path with small steps and a thin curve that stays near it, between 0.1 and 0.9. Two dashed curves lie above and below "
       "them, nearest to each other in the middle and farther apart at both ends.")


@figure("p7-dnkc-quantile-process", size=(WIDE * 1.06, 2.3), aspect="auto", alt=ALT)
def quantile_process(c):
    c.axes(A, B, -EDGE, EDGE, xlabel="u", ylabel="", xticks=[0.1, 0.3, 0.5, 0.7, 0.9], yticks=[-3, 0, 3], over=0.03, zero="",
           origin=(A, -EDGE))
    c.segment((A, 0), (B, 0), color="muted", width=0.4)
    for s in (-1.96, 1.96):
        c.curve([(u, s * deviation(u)) for u in US[::8]], color="ink", width=0.6, dash="dashed")
    c.curve(STEPS, width=1.1)
    c.curve(LINE, color="ink", width=0.5)
