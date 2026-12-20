"""P3, Chapter 10, fig:mart-doubling. A player repeats the doubling strategy with at most ten bets.

Each round of the strategy bets 1, 2, 4, ... on fair coins until the first win, for at most ten bets. It wins 1
with probability 1 - 2^-10 and loses 1023 with probability 2^-10. numpy seed 4 plays 3000 rounds. The panel draws
the total gain after each round. The program checks that the total is the number of won rounds minus 1023 times
the number of lost rounds, and that at least one round is lost.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(4)
R = 3000
TOSSES = rng.integers(0, 2, size=(R, 10))
WON = TOSSES.max(axis=1) == 1
GAIN = np.where(WON, 1, -1023)
TOTAL = np.concatenate([[0], np.cumsum(GAIN)])
assert TOTAL[-1] == WON.sum() - 1023 * (~WON).sum()
assert (~WON).sum() >= 1
LOSSES = np.flatnonzero(~WON)
LO = min(-200, int(TOTAL.min()) - 100)
HI = int(TOTAL.max()) + 200

ALT = ("One panel. A line that climbs steadily by one unit per round, with one or more sudden drops of about a "
       "thousand units, at the rare rounds where ten bets in a row are lost.")


@figure("p3-mart-doubling", size=(FULL, 1.9), panels=1, aspect="auto", alt=ALT)
def doubling(a):
    a.axes(0, 30, LO / 100, HI / 100, xlabel="", ylabel="", xticks=[10, 20, 30],
           xticklabels=["1000", "2000", "3000"], yticks=[-5, 0, 5, 10], yticklabels=["-500", "0", "500", "1000"],
           origin=(0, LO / 100), over=0.5)
    a.path([(0, 0), (30, 0)], color="light", width=0.4)
    a.curve([(r / 100, float(TOTAL[r]) / 100) for r in range(0, R + 1, 5)] + [(R / 100, float(TOTAL[R]) / 100)],
            color="series1", width=0.8)
    for r in LOSSES:
        a.point(((r + 1) / 100, float(TOTAL[r + 1]) / 100), color="series2", r=1.8)
    a.label((30.5, LO / 100), r"\text{rounds}", pos="above left", size="footnotesize")
    a.label((0, HI / 100), r"\text{total gain}", pos="right", size="footnotesize")
