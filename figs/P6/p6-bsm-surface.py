"""P6, Chapter 11, fig:bsm-surface. Contour lines of the price of a call.

The lines v(t, S) = c of the price of the call with the strike 100, the maturity 1, the rate 0.05 and the volatility
0.2, for the levels c = 1, 5, 10, 20, 30 and 40, in the plane of the time t in [0, 1] and the price S in [60, 150].
Each line is found by bisection in S, since v is increasing in S, on 200 times; at t = 1 it ends at the point
S = 100 + c of the payoff. The program checks that the line of the level 1 rises from about 75.2 to 101.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bsm import K, R, SIGMA, call

LEVELS = (1, 5, 10, 20, 30, 40)
TIMES = np.concatenate([np.linspace(0, 0.98, 99), 1 - np.geomspace(0.02, 1e-5, 60)])


def level(c, t):
    """The stock price S with v(t, S) = c, by bisection."""
    lo, hi = 1.0, 400.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if call(mid, K, 1 - t, R, SIGMA) < c:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


LINES = {c: [(round(float(t), 5), round(level(c, t), 3)) for t in TIMES] + [(1.0, 100.0 + c)] for c in LEVELS}

assert abs(LINES[1][0][1] - 75.23) < 0.01 and abs(LINES[1][-2][1] - 101.0) < 0.01
for c in LEVELS:
    s = [p[1] for p in LINES[c]]
    assert all(x < y + 1e-9 for x, y in zip(s, s[1:])) and 60 < s[0] and s[-1] < 160

ALT = ("A plot of six contour lines of the call price, one for each level, in the plane of the time from 0 to 1 "
       "and the stock price from 60 to 150. All lines have the same colour. Each line rises and ends at the time 1 "
       "at the height 100 plus its level: 101, 105, 110, 120, 130 and 140. The lowest line starts near 75 at the "
       "time 0 and climbs steeply near the end; the upper lines start near 90, 99, 113, 124 and 135 and are almost "
       "straight. Each line carries its level as a small number near the time 0.5.")


@figure("p6-bsm-surface", size=(FULL, 2.4), aspect="auto", alt=ALT)
def surface(c):
    c.axes(0, 1, 60, 150, xlabel="t", ylabel="S", xticks=[0.25, 0.5, 0.75, 1], yticks=[80, 100, 120, 140],
           over=0.04, origin=(0, 60), zero="")
    for lev in LEVELS:
        c.curve(LINES[lev], color="series1", width=0.9)
        c.label((0.5, round(level(lev, 0.5), 3)), str(lev), pos="above", size="footnotesize", halo=True)
