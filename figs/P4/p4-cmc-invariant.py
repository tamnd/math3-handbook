"""P4, Chapter 2, fig:cmc-invariant. The excursion measure of the reflected walk against its invariant measure.

The walk steps up with the probability p = 0.4 and down with the probability 0.6, and stays at 0 when it cannot
step down. The program runs 20000 excursions from 0, from numpy seed 4, and counts the visits to each y in them,
with the time 0 and without the return. It draws the mean counts for y = 0, ..., 10 as bars and mu_0(y) = (2/3)^y as
dots. It checks that the bar at 0 is exactly 1, that each other bar is within 0.03 of (2/3)^y, and that the mean
length of an excursion is within 0.1 of m_0 = 3.
"""

import numpy as np

from _cmc import walk_step
from mhb.figlib import FULL, figure

P, RUNS, YMAX = 0.4, 20000, 10
rng = np.random.default_rng(4)
VISITS = np.zeros(200)
STEPS = 0
for _ in range(RUNS):
    y = 0
    while True:
        VISITS[y] += 1
        y = walk_step(rng, y, P)
        STEPS += 1
        if y == 0:
            break
MU = VISITS / RUNS
EXACT = (2 / 3) ** np.arange(YMAX + 1)
assert MU[0] == 1 and np.abs(MU[1:YMAX + 1] - EXACT[1:]).max() < 0.03
assert abs(STEPS / RUNS - 3) < 0.1

if __name__ == "__main__":
    print(f"mean length {STEPS / RUNS:.4f}; largest gap {np.abs(MU[:YMAX + 1] - EXACT).max():.4f}")

ALT = ("Bars at y = 0 to 10 that fall from 1 by a factor of about two thirds at each step, with a dot on top of each "
       "bar at the value (2/3) to the power y.")


@figure("p4-cmc-invariant", size=(FULL, 2.0), aspect="auto", alt=ALT)
def invariant(c):
    c.axes(-0.7, YMAX + 0.7, 0, 1.08, xlabel="y", ylabel="", xticks=list(range(0, YMAX + 1, 2)),
           yticks=[0.5, 1], over=0.1, origin=(-0.7, 0), zero="")
    for y in range(YMAX + 1):
        c.region([(y - 0.35, 0), (y + 0.35, 0), (y + 0.35, MU[y]), (y - 0.35, MU[y])], color="series1",
                 edge="series1", width=0.3)
        c.point((float(y), float(EXACT[y])), color="series2", r=1.4)
    c.label((3.2, 0.62), r"\mu_0(y) = (2/3)^y", pos="right", color="series2", size="footnotesize")
