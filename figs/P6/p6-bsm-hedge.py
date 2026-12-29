"""P6, Chapter 11, fig:bsm-hedge. One path of a delta hedge.

(a) One path of the stock under P with mu = 0.1 and sigma = 0.2 at 253 dates of [0, 1], from SplitMix64 with the seed
1105, as in HedgePath of examples/P6/blackscholes, and the strike 100 (dashed). (b) The value V_t of the delta hedge
of the call with the strike 100 rebalanced at the 252 dates (solid), and the price v(t, S_t) of the call (dashed),
which is the payoff at t = 1. The program checks S_1 = 86.6511 and V_1 = 0.3423 of Section 11.6.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bsm import hedge, thin

N = 252
STOCK, VALUE, PRICE = (x[0] for x in hedge(1105, 1, N))
TIMES = np.linspace(0, 1, N + 1)

assert abs(STOCK[-1] - 86.6511) < 5e-5 and abs(VALUE[-1] - 0.3423) < 5e-5 and PRICE[-1] == 0
assert 82 < STOCK.min() and STOCK.max() < 103 and np.abs(VALUE - PRICE).max() < 0.5 and VALUE.max() < 12

ALT = ("Two panels over the time from 0 to 1. The first one shows a random path of the stock that starts at 100, "
       "moves around 100, falls to about 88, comes back to 100 near the time 0.6, then falls to about 83 and ends near "
       "87, below a dashed horizontal line at 100. "
       "The second one shows two curves that almost coincide: they start near 10.5, move up and down with the stock, "
       "and fall to near 0 at the end, the solid one ending a little above the dashed one.")


@figure("p6-bsm-hedge", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def hedged(a, b):
    a.axes(0, 1, 80, 105, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[85, 90, 95, 100], over=0.05,
           origin=(0, 80), zero="")
    a.path([(0, 100), (1, 100)], color="ink", width=0.5, dash="dashed")
    a.path(thin(TIMES, STOCK, 253), color="series1", width=0.7)
    b.axes(0, 1, 0, 12.8, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[0, 4, 8, 12], over=0.05, zero="")
    b.path(thin(TIMES, PRICE, 253), color="series2", width=0.9, dash="dashed")
    b.path(thin(TIMES, VALUE, 253), color="series1", width=0.7)
