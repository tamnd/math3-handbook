"""N16, Chapter 3, fig:bkh-logistic. The averages of log|4 - 8x| along ten orbits of the logistic map.

For x = sin(pi t)^2 the logistic map doubles t, and |4 - 8x| = 4|cos(2 pi t)|. The program takes the points t from
random binary digits, so the orbits are exact up to rounding. It checks the map at the first points and the formula
A_N f = log 2 + (log T^(N+1)x - log Tx) / (2N) of the text. It asserts that the averages at N = 10^4 are within 0.002
of log 2.
"""

import math
import random

from mhb.figlib import FULL, figure

N = 10 ** 4
KEEP = set(range(1, 101)) | {round(10 ** (k / 80)) for k in range(160, 321)}


def averages(seed):
    bits = bin(random.Random(seed).getrandbits(N + 80) | 1 << (N + 80))[3:]
    ts = [int(bits[n:n + 60], 2) / 2 ** 60 for n in range(N + 2)]
    xs = [math.sin(math.pi * t) ** 2 for t in ts]
    s, out = 0.0, []
    for n in range(N):
        if n < 40:
            assert abs(4 * xs[n] * (1 - xs[n]) - xs[n + 1]) < 1e-12
        s += math.log(4 * abs(math.cos(2 * math.pi * ts[n])))
        if n + 1 in KEEP:
            want = math.log(2) + (math.log(xs[n + 2]) - math.log(xs[1])) / (2 * (n + 1))
            assert abs(s / (n + 1) - want) < 1e-6
            out.append((math.log10(n + 1), s / (n + 1)))
    return out


RUNS = [averages(seed) for seed in range(1, 11)]
assert all(abs(run[-1][1] - math.log(2)) < 0.002 for run in RUNS)
LOW = min(y for run in RUNS for _, y in run)
assert -2 < LOW and max(y for run in RUNS for _, y in run) <= math.log(4)

ALT = ("Ten curves against N from 1 to 10000 on a logarithmic scale. For small N they lie between -1.8 and 1.4 with "
       "sharp jumps down. From N = 100 on they are close to the dashed line at 0.693.")


@figure("n16-bkh-logistic", size=(FULL, 2.4), aspect="auto", alt=ALT)
def logistic(c):
    c.axes(0, 4.15, -2, 1.5, xlabel="N", ylabel="A_N f(x)", origin=(0, -2), xticks=[0, 1, 2, 3, 4],
           xticklabels=["1", "10", "10^2", "10^3", "10^4"], yticks=[-1, 0, math.log(2)],
           yticklabels=["-1", "0", r"\log 2"], over=0.0)
    for k, run in enumerate(RUNS):
        c.polyline(run, color="accent" if k % 3 == 0 else "muted", width=0.7)
    c.segment((0, math.log(2)), (4, math.log(2)), color="ink", width=0.8, dash="dashed")
