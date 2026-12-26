"""N10, Chapter 6, fig:rotn-periodic. The map of eq:rotn-arnold with omega = 0.405 and K = 0.9, which has rho = 2/5.

Panel (a) is the graph of g(x) = F^5(x) - x - 2 on [0, 1]; panel (b) the attracting 5-cycle on the circle. The
program computes rho from an orbit of 10^5 steps, finds the ten zeros of g on a grid of 4000 points refined by
bisection, checks that the slopes alternate in sign, that the zeros with a negative slope form one orbit of f (the
attracting cycle, through 0.0322, with the multiplier (F^5)' between 0 and 1), and that f moves each point of the
cycle two places forward among the five, as R_{2/5} does.
"""

import math

import numpy as np
from n10rotn import arnold, rotation_number

from mhb.figlib import FULL, figure, style

F = arnold(0.405, 0.9)


def F5(x):
    for _ in range(5):
        x = F(x)
    return x


def g(x):
    return F5(x) - x - 2


def dF(x):
    return 1 + 0.9 * math.cos(2 * math.pi * x)


assert abs(rotation_number(F, 10**5) - 0.4) < 1e-4
X = np.arange(4001) / 4000
V = g(X)
ZEROS = []
for i in range(4000):
    if V[i] == 0 or V[i] * V[i + 1] < 0:
        lo, hi = X[i], X[i + 1]
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if (g(mid) < 0) == (g(lo) < 0) else (lo, mid)
        ZEROS.append((lo + hi) / 2)
assert len(ZEROS) == 10, ZEROS
SLOPE = [(g(z + 1e-7) - g(z - 1e-7)) / 2e-7 for z in ZEROS]
assert all(SLOPE[i] * SLOPE[i + 1] < 0 for i in range(9))
ATT = [z for z, s in zip(ZEROS, SLOPE) if s < 0]
REP = [z for z, s in zip(ZEROS, SLOPE) if s > 0]
assert abs(ATT[0] - 0.0322) < 5e-5, ATT
CYCLE = [ATT[0]]
for _ in range(4):
    CYCLE.append(float(F(CYCLE[-1]) % 1))
assert all(min(abs(c - a) for a in ATT) < 1e-8 for c in CYCLE)
mult = 1.0
for c in CYCLE:
    mult *= dF(c)
assert 0 < mult < 1, mult
rank = {c: sorted(CYCLE).index(c) for c in CYCLE}
assert all((rank[CYCLE[(j + 1) % 5]] - rank[CYCLE[j]]) % 5 == 2 for j in range(5))

ALT = ("Two panels. Left: a wavy curve over [0, 1] crossing a dashed line at height 0 ten times; filled dots mark "
       "the five crossings where it goes down, hollow dots the five where it goes up. Right: a circle with five dots "
       "numbered 0 to 4 in the order of the orbit; going around the circle the numbers read 0, 3, 1, 4, 2.")


@figure("n10-rotn-periodic", size=(FULL, 2.3), panels=2, share=False, aspect="auto", ratios=(1.4, 1.0), alt=ALT)
def periodic(a, b):
    ymax = float(np.abs(V).max())
    a.view(-0.08, 1.12, -ymax * 1.3, ymax * 0.7)
    a.axes(0, 1, -ymax * 1.1, ymax * 0.6 - 0.05, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0], yticklabels=["0"],
           origin=(0, -ymax * 1.1), zero="", over=0.05)
    a.path([(0, 0), (1, 0)], color="muted", width=style.CTRL, dash="dashed")
    a.path(list(zip(X[::8], V[::8])), color="ink", width=style.CURVE)
    for z in ATT:
        a.point((z, 0), color="accent", r=1.6)
    for z in REP:
        a.point((z, 0), color="accent", hollow=True, r=1.6)
    a.caption = "$F^5(x) - x - 2$"
    b.view(-1.45, 1.45, -1.45, 1.45)
    b.circle((0, 0), 1, color="muted", width=style.CONSTR)
    for j, c in enumerate(CYCLE):
        t = 2 * math.pi * c
        u = (math.cos(t), math.sin(t))
        b.point(u, color="accent", r=1.8)
        b.label((1.25 * u[0], 1.25 * u[1]), str(j), pos="center", size="footnotesize")
    b.caption = "the attracting cycle"
