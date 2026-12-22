"""P4, Chapter 11, fig:bpth-local-maxima. The local maxima of one path on the grids of mesh 2^-5 and 2^-9.

A grid time counts if its value is larger than the values at its two neighbours. The program checks the two counts of
the caption.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bpth import walk

PATH = walk(4, 9)
assert -0.5 < PATH.min() and PATH.max() < 1.5


def tops(b):
    return np.flatnonzero((b[1:-1] > b[:-2]) & (b[1:-1] > b[2:])) + 1


assert [len(tops(PATH[::16])), len(tops(PATH))] == [8, 134]

ALT = ("Two panels with the same random path over the times from 0 to 1. The first one joins 33 values and has eight dots, "
       "one at each peak. The second one joins 513 values, and its 134 dots are spread over the whole time axis.")


@figure("p4-bpth-local-maxima", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def maxima(*panels):
    for c, n in zip(panels, (5, 9)):
        b = PATH[::2 ** (9 - n)]
        c.axes(0, 1, -0.5, 1.5, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[1], over=0.1, zero="")
        c.path([(k / 2 ** n, round(float(y), 5)) for k, y in enumerate(b)], color="series1", width=0.8 if n == 5 else 0.5)
        for k in tops(b):
            c.point((int(k) / 2 ** n, round(float(b[k]), 5)), color="series2", r=1.6 if n == 5 else 0.9)
        c.caption = f"mesh $2^{{-{n}}}$"
