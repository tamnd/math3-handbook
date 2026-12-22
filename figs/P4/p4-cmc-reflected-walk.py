"""P4, Chapter 2, fig:cmc-reflected-walk. The reflected walk on N with a drift up, no drift and a drift down.

The walk steps up with the probability p and down with the probability 1 - p, and stays at 0 when it cannot step
down. The program draws one path of 1000 steps from 0 for each of p = 0.6, 0.5 and 0.4, from numpy seed 7 (one
generator for the three paths, in this order). It checks that the path with p = 0.6 ends above 120, near
1000 (2p - 1) = 200, and visits 0 at most 20 times; that the path with p = 0.4 never goes above 20; and that the
path with p = 0.5 visits 0 at least 5 times after the step 100.
"""

import numpy as np

from _cmc import reflected
from mhb.figlib import FULL, figure

STEPS = 1000
rng = np.random.default_rng(7)
PATHS = {p: reflected(rng, p, STEPS) for p in (0.6, 0.5, 0.4)}
UP, ZERO, DOWN = PATHS[0.6], PATHS[0.5], PATHS[0.4]
assert UP[-1] > 120 and (UP == 0).sum() <= 20
assert DOWN.max() <= 20
assert (ZERO[100:] == 0).sum() >= 5

if __name__ == "__main__":
    for p, x in PATHS.items():
        print(f"p = {p}: end {x[-1]}, max {x.max()}, visits to 0 {(x == 0).sum()}")

ALT = ("Three random paths over 1000 steps, starting at 0. The path for p = 0.6 climbs roughly along a line to about "
       "200. The path for p = 0.5 wanders up and down and touches 0 now and then. The path for p = 0.4 stays in a "
       "low band near 0.")


@figure("p4-cmc-reflected-walk", size=(FULL, 2.3), aspect="auto", alt=ALT)
def reflected_walk(c):
    top = int(max(x.max() for x in PATHS.values())) + 10
    c.axes(0, STEPS, 0, top, xlabel="n", ylabel="X_n", xticks=[250, 500, 750, 1000], yticks=None, over=20,
           origin=(0, 0))
    style = {0.6: ("series1", "solid"), 0.5: ("series2", "solid"), 0.4: ("series3", "solid")}
    for p, x in PATHS.items():
        col, dash = style[p]
        c.curve([(float(n), float(x[n])) for n in range(STEPS + 1)], color=col, width=0.7, dash=dash)
        c.label((float(STEPS), float(max(x[-1], 16))), rf"p = {p}", pos="right", color=col, size="scriptsize")
