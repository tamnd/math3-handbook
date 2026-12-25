"""P5, Chapter 2, fig:mutu-contraction. The contraction factor (1 - 2p)^2 and the information 1 - h(p) of one noisy bit.

The program checks the values at p = 0.1, and that the factor is not below the information for any noise p.
"""

import numpy as np

from mhb.figlib import FULL, figure


def factor(p):
    return (1 - 2 * p) ** 2


def info(p):
    return 1.0 if p == 0 else float(1 + p * np.log2(p) + (1 - p) * np.log2(1 - p))


GRID = np.concatenate([[0], np.geomspace(1e-4, 0.05, 60), np.linspace(0.055, 0.5, 90)])
assert np.allclose([factor(0.1), info(0.1)], [0.64, 0.531], atol=5e-4)
assert all(info(p) <= factor(p) + 1e-12 for p in GRID)

ALT = ("Two decreasing curves for p from 0 to 0.5. Both start at the height 1 and end at the height 0. The solid "
       "curve for the factor is above the dashed curve for the information. At p = 0.1 a dashed vertical line meets "
       "the curves at the heights 0.640 and 0.531.")


@figure("p5-mutu-contraction", size=(FULL, 2.3), aspect="auto", alt=ALT)
def contraction(c):
    c.axes(0, 0.5, 0, 1.05, xlabel="p", ylabel="", xticks=[0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0.5, 1], over=0.02)
    c.curve([(p, factor(p)) for p in GRID])
    c.curve([(p, info(p)) for p in GRID], color="ink", width=1.0, dash="dashed")
    c.helper((0.1, 0), (0.1, factor(0.1)))
    c.point((0.1, factor(0.1)), "0.640", pos="above right", color="accent", r=1.9)
    c.point((0.1, info(0.1)), "0.531", pos="below left", color="ink", r=1.9)
    c.label((0.2, 0.42), "(1 - 2p)^2", pos="above right", color="accent")
    c.label((0.17, 0.24), "1 - h(p)", pos="below left")
