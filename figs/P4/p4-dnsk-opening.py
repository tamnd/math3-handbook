"""P4, Chapter 13, fig:dnsk-opening. Rescaled walks with 10, 100 and 10000 steps, for two laws of the step.

Seed 13. The same generator gives the steps +1, -1 and then the steps E - 1 for each n.
"""

import numpy as np
from _dnsk import coin, expo, rescaled, thin

from mhb.figlib import FULL, figure

rng = np.random.default_rng(13)
SIZES = (10, 100, 10000)
PATHS = [(rescaled(coin(rng, n)), rescaled(expo(rng, n))) for n in SIZES]
assert max(abs(p).max() for pair in PATHS for p in pair) < 2.2

ALT = ("Three panels with the time from 0 to 1. Each has two paths from 0 in two colours. For 10 steps the paths are "
       "polygons with few corners, and one of them has only edges of two slopes. For 100 steps they are ragged. For "
       "10000 steps both are ragged and look alike.")


@figure("p4-dnsk-opening", size=(FULL, 1.9), panels=3, aspect="auto", alt=ALT)
def opening(*cells):
    for c, n, (p, q) in zip(cells, SIZES, PATHS):
        c.axes(0, 1, -2.2, 2.2, xlabel="t", ylabel="", xticks=[1], yticks=[-1, 1], over=0.17, zero="", halo=True)
        t = np.arange(n + 1) / n
        w = 0.9 if n == 10 else 0.6 if n == 100 else 0.4
        c.curve(thin(t, p, 170), color="series1", width=w)
        c.curve(thin(t, q, 170), color="series2", width=w)
        c.caption = f"n = {n}"
