"""P4, Chapter 5, fig:ppp-compound. The claims and the surplus of a simulated insurer, numpy seed 8.

Claims with the exponential law of mean 1 come at the rate 1 on [0, 40], the premium rate is 1.25 and the capital is
5. Panel (a) draws the total of the claims with its mean t, panel (b) the surplus 5 + 1.25 t minus the total. The
program checks that the surplus at the end is 5 + 1.25 * 40 minus the total.
"""

import numpy as np

from _ppp import steps
from mhb.figlib import FULL, figure

rng = np.random.default_rng(8)
END, C, U = 40.0, 1.25, 5.0
n = rng.poisson(END)
T, XI = np.sort(END * rng.random(n)).tolist(), rng.exponential(1.0, n).tolist()
S = steps(T, XI, END)
SUR = [(t, U + C * t - y) for t, y in S]
assert abs(S[-1][1] - sum(XI)) < 1e-9 and abs(SUR[-1][1] - (U + C * END - sum(XI))) < 1e-9
LOW, HIGH = min(y for _, y in SUR), max(y for _, y in SUR)
RUIN = LOW < 0

ALT = (f"Two panels over the times 0 to 40. (a) A staircase with {n} jumps of random size that ends at "
       f"{sum(XI):.1f}. It stays near the dashed line through the origin with the slope 1 up to about the time 30 and "
       f"then falls behind it. (b) The surplus: a path that starts at 5, "
       f"rises with the slope 1.25 and drops at each claim. Its lowest value is {LOW:.1f}" +
       (", so the insurer is ruined." if RUIN else ", so the insurer is not ruined in this time."))


@figure("p4-ppp-compound", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def compound(a, b):
    top = max(S[-1][1], END) * 1.06
    a.axes(0, 42, 0, top, xlabel="t", ylabel="", xticks=[0, 20, 40], yticks=[0, 20, 40], over=0.6, origin=(0, 0),
           zero="")
    a.segment((0, 0), (END, END), color="muted", width=0.7, dash="dashed")
    a.curve(S, color="series1", width=0.9)
    lo = min(0.0, LOW) - 0.5
    b.axes(0, 42, lo, HIGH + 1, xlabel="t", ylabel="", xticks=[0, 20, 40],
           yticks=[k for k in (0, 5, 10, 15, 20, 25, 30) if k < HIGH], over=0.3, origin=(0, lo), zero="")
    b.segment((0, 0), (END, 0), color="light", width=0.5)
    b.curve(SUR, color="series2", width=0.9)
