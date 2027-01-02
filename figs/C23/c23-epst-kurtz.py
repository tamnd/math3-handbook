"""C23, Chapter 5, fig:epst-kurtz. The fraction I(t)/n of infected people in the Markov SIR chain (infection rate
lambda S I / n with lambda = 2, recovery rate 1) next to the solution i(t) of s' = -2 s i, i' = 2 s i - i with
s(0) = 1 and i(0) = 0.01, for t in [0, 15]. Three runs have n = 100 and I(0) = 1; one run has n = 10 000 and
I(0) = 100.

The runs come from the fixed seed 20270105 of Python's random module. The program checks the peak
1.01 - (1 + ln 2)/2 = 0.1634 of the solution (thm:sirm-final-size), that one of the runs with n = 100 takes off and
two die out early, and that the run with n = 10 000 stays within 0.03 of the solution.
"""

import math
import random

from mhb.figlib import FULL, figure

LAM, TMAX, H = 2.0, 15.0, 0.01


def solution():
    s, i, out = 1.0, 0.01, [0.01]
    f = lambda s, i: (-LAM * s * i, LAM * s * i - i)  # noqa: E731
    for _ in range(int(TMAX / H)):
        a1, b1 = f(s, i)
        a2, b2 = f(s + H / 2 * a1, i + H / 2 * b1)
        a3, b3 = f(s + H / 2 * a2, i + H / 2 * b2)
        a4, b4 = f(s + H * a3, i + H * b3)
        s, i = s + H / 6 * (a1 + 2 * a2 + 2 * a3 + a4), i + H / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        out.append(i)
    return out


def chain(r, n, m):
    t, s, i, path = 0.0, n, m, [(0.0, m / n)]
    while i > 0:
        up = LAM * s * i / n
        t += r.expovariate(up + i)
        if t > TMAX:
            break
        if r.random() * (up + i) < up:
            s, i = s - 1, i + 1
        else:
            i -= 1
        path.append((t, i / n))
    return path


def at(path, t):
    j = 0
    while j + 1 < len(path) and path[j + 1][0] <= t:
        j += 1
    return path[j][1]


SOL = solution()
assert abs(max(SOL) - (1.01 - (1 + math.log(2)) / 2)) < 1e-4
rng = random.Random(20270105)
SMALL = [chain(rng, 100, 1) for _ in range(3)]
BIG = chain(rng, 10000, 100)
TOPS = sorted(max(y for _, y in p) for p in SMALL)
assert TOPS[0] < 0.05 and TOPS[1] < 0.05 and TOPS[2] > 0.1
GRID = [k * 0.05 for k in range(301)]
assert max(abs(at(BIG, t) - SOL[round(t / H)]) for t in GRID) < 0.03


def steps(path):
    pts = []
    for (t0, y0), (t1, _) in zip(path, path[1:] + [(TMAX if path[-1][1] > 0 else path[-1][0], 0)]):
        pts += [(t0, y0), (t1, y0)]
    return pts


ALT = ("Time from 0 to 15 across, infected fraction from 0 to 0.2 up. The solution of the equation rises from 0.01 "
       "to a peak of 0.163 near t = 4 and falls to 0. The run with n = 10 000 follows it closely. Of the three runs "
       "with n = 100, two die out before t = 2, and one takes off later, reaches a peak of 0.17 and ends near t = 12.")


@figure("c23-epst-kurtz", size=(0.8 * FULL, 2.4), aspect="auto", alt=ALT)
def kurtz(c):
    c.axes(0, 15.4, 0, 0.2, xlabel="t", ylabel="I/n", xticks=[5, 10, 15], yticks=[0.1, 0.2], over=0.01)
    for p in SMALL:
        c.polyline(steps(p), color="series2", width=0.5)
    c.polyline([(t, at(BIG, t)) for t in GRID], color="series1", width=0.8)
    c.curve([(k * H, y) for k, y in enumerate(SOL)], color="ink", dash="dashed", width=0.8)
    c.label((2.6, 0.15), "n = 10\\,000", pos="left", size="footnotesize", color="series1")
    c.label((7.4, 0.15), "n = 100", pos="right", size="footnotesize", color="series2")
    c.label((9.5, 0.03), "i(t)", pos="above right", size="footnotesize")
