"""P5, Chapter 7, fig:cpty-curves. The capacities 1 - h(e) and 1 - a of two channels.

The program checks the values of the chapter: about one half for a bit that is flipped with the chance 0.11, and 0.89
for a bit that is lost with this chance.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def symmetric(e):
    e = np.clip(e, 1e-15, 1 - 1e-15)
    return 1 + e * np.log2(e) + (1 - e) * np.log2(1 - e)


assert np.isclose(symmetric(0.11), 0.5, atol=1e-3) and np.isclose(symmetric(0.5), 0)
assert np.isclose(symmetric(1), 1) and np.isclose(1 - 0.11, 0.89)
GRID = (1 - np.cos(np.linspace(0, np.pi, 161))) / 2   # more points near 0 and 1, where the curve is steep
assert np.all(symmetric(GRID[(GRID > 1e-6) & (GRID < 0.5)]) < 1 - GRID[(GRID > 1e-6) & (GRID < 0.5)])

ALT = ("Two graphs over the numbers from 0 to 1. The capacity of the erasure channel is a line that falls from 1 to 0. "
       "The capacity of the symmetric channel is a curve that falls steeply from 1 to 0 at one half and rises again "
       "to 1. At 0.11 there are dots at the heights 0.5 on the curve and 0.89 on the line.")


@figure("p5-cpty-curves", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def curves(c):
    c.axes(0, 1, 0, 1, xlabel="\\varepsilon, \\alpha", ylabel="C", xticks=[0.11, 0.5, 1], yticks=[0.5, 1], over=0.07)
    c.helper((0.11, 0), (0.11, 0.89))
    c.segment((0, 1), (1, 0), color="ink", width=0.9)
    c.curve(list(zip(GRID, symmetric(GRID))))
    c.point((0.11, 0.89), color="ink", r=2)
    c.point((0.11, float(symmetric(0.11))), color="accent", r=2)
    c.label((0.11, 0.89), "0.89", pos="above right", size="footnotesize", gap=2)
    c.label((0.11, 0.5), "0.50", pos="below left", size="footnotesize", gap=2, halo=True)
    c.label((0.42, 0.58), "1 - \\alpha", pos="above right", size="footnotesize", gap=2)
    c.label((0.86, float(symmetric(0.86))), "1 - h(\\varepsilon)", pos="right", size="footnotesize", gap=4,
            color="accent")
