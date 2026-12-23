"""N16, Chapter 3, fig:bkh-pointwise. The averages of the indicator function of [0, 1/2) along twenty orbits.

The map is the doubling map. T^n x is in [0, 1/2) exactly if the binary digit n + 1 of x is 0, so 10^5 random digits
give an exact orbit. The program asserts that all averages are within 0.01 of 1/2 at N = 10^5.
"""

import math
import random

from mhb.figlib import FULL, figure

N, ORBITS = 10 ** 5, 20
KEEP = sorted({round(10 ** (k / 60)) for k in range(301)})


def averages(seed):
    bits, s, out = bin(random.Random(seed).getrandbits(N) | 1 << N)[3:], 0, []
    keep = set(KEEP)
    for n, b in enumerate(bits, 1):
        s += b == "0"
        if n in keep:
            out.append((math.log10(n), s / n))
    return out


RUNS = [averages(seed) for seed in range(1, ORBITS + 1)]
assert all(abs(run[-1][1] - 0.5) < 0.01 for run in RUNS)

ALT = ("Twenty curves against N from 1 to 100000 on a logarithmic scale. They start at 0 or 1, cross each other often, "
       "and lie in a band around one half that becomes narrower to the right.")


@figure("n16-bkh-pointwise", size=(FULL, 2.4), aspect="auto", alt=ALT)
def pointwise(c):
    c.axes(0, 5.2, 0, 1, xlabel="N", ylabel="A_N f(x)", xticks=[0, 1, 2, 3, 4, 5],
           xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5"], yticks=[0.5, 1], yticklabels=["0.5", "1"], over=0.0)
    for k, run in enumerate(RUNS):
        c.polyline(run, color="accent" if k % 4 == 0 else "muted", width=0.6)
    c.segment((0, 0.5), (5, 0.5), color="ink", width=0.8, dash="dashed")
