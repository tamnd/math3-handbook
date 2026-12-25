"""P4, Chapter 8, fig:brp-borel. The Borel law: a simulation for m = 0.5, and the tails for four values of m.

The simulation has 10 000 lines from numpy seed 3. The program checks each fraction against the formula, the slope of
the critical tail, and the level 1 - q = 0.314 of the tail for m = 1.2.
"""

import math

import numpy as np

from _brp import bar, extinction
from mhb.figlib import FULL, figure


def borel(m, n):
    return math.exp(-m * n + (n - 1) * math.log(m * n) - math.lgamma(n + 1))


rng = np.random.default_rng(3)
RUNS, COUNT = 10000, np.zeros(9)
for _ in range(RUNS):
    total = z = 1
    while z and total < 1000:
        z = rng.poisson(0.5 * z)
        total += z
    if total <= 8:
        COUNT[total] += 1
SIM = COUNT / RUNS
for n in range(1, 9):
    assert abs(SIM[n] - borel(0.5, n)) < 3 * math.sqrt(borel(0.5, n) / RUNS)


def tail(m, top=1000):
    s, out = 1.0, []
    for n in range(1, top + 1):
        s -= borel(m, n)
        out.append(s)
    return out


TAILS = {m: tail(m) for m in (0.5, 0.9, 1.0, 1.2)}
assert abs(TAILS[1.0][999] - 0.0252) < 5e-5
assert abs(math.log10(TAILS[1.0][999] / TAILS[1.0][99]) + 0.5) < 0.005
assert abs(1 - extinction(lambda s: math.exp(-1.2 * (1 - s))) - 0.314) < 5e-4 and abs(TAILS[1.2][999] - 0.314) < 5e-4
FLOOR = 1e-3

ALT = ("Two panels. (a) Eight bars of the Borel law for m = 0.5, from 0.607 at n = 1 down to almost 0, with a dot of "
       "the simulation at the top of each bar. (b) Four tails for n from 1 to 1000 on two log scales. The curves for "
       "m = 0.5 and m = 0.9 bend down and leave the picture at the bottom. The one for m = 1 is almost straight, and "
       "the one for m = 1.2 becomes level near 0.3.")


@figure("p4-brp-borel", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def borel_law(a, b):
    a.axes(0.4, 8.7, 0, 0.65, xlabel="n", ylabel=r"\mathbb{P}(N = n)", xticks=list(range(1, 9)), yticks=[0.2, 0.4, 0.6],
           over=0.1, origin=(0.4, 0))
    for n in range(1, 9):
        bar(a, n - 0.36, n + 0.36, borel(0.5, n), "series1")
        a.point((n, float(SIM[n])), color="series2", r=1.7)
    a.caption = "$m = 0.5$, formula and simulation"
    lo = math.log10(FLOOR)
    b.axes(0, 3, lo, 0, xlabel="n", ylabel=r"\mathbb{P}(N > n)", xticks=[0, 1, 2, 3],
           xticklabels=["1", "10", "10^2", "10^3"], yticks=[-3, -2, -1, 0], yticklabels=["10^{-3}", "10^{-2}", "0.1", "1"],
           over=0.15, origin=(0, lo))
    ns = sorted({int(round(10 ** t)) for t in np.linspace(0, 3, 120)})
    names = {0.5: ("series3", (1.12, -2.1), "right"), 0.9: ("series4", (2.27, -2.1), "right"),
             1.0: ("series1", (2.3, -1.3), "above right"), 1.2: ("series2", (2.3, -0.5), "above")}
    for m, t in TAILS.items():
        pts, col = [], names[m][0]
        for n in ns:
            if t[n - 1] > FLOOR:
                pts.append((math.log10(n), math.log10(t[n - 1])))
            else:
                k = next(j for j in range(1, 1001) if t[j - 1] <= FLOOR)
                u, v = math.log10(t[k - 2]), math.log10(t[k - 1])
                f = (u - lo) / (u - v)
                pts.append((math.log10(k - 1) + f * math.log10(k / (k - 1)), lo))
                break
        b.curve(pts, color=col, width=0.9)
        b.label(names[m][1], f"m = {m:g}", pos=names[m][2], size="footnotesize", color=col)
    b.caption = "tails on log scales"
