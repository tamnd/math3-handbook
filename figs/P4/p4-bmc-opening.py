"""P4, Chapter 10, fig:bmc-opening. One simulated Brownian path on grids of 16, 256 and 65536 steps.

The path is made once on the finest grid, and the coarser panels take its values at the coarser times. The program
checks the largest steps 0.723, 0.153 and 0.0179 that the text names. A long path is thinned for the drawing: each of
420 columns keeps its least and its largest value.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bmc import max_steps, thin, walk

PATH = walk(2, 16)
M = max_steps(PATH)
assert abs(M[4] - 0.723) < 5e-4 and abs(M[8] - 0.1535) < 5e-4 and abs(M[16] - 0.0179) < 5e-5
LOW, HIGH = float(PATH.min()), float(PATH.max())
assert -1.5 < LOW and HIGH < 1.5

ALT = ("Three panels with the same random path over the times from 0 to 1. The first one has 16 long straight pieces, "
       "the second one 256 short ones, and the third one looks like a ragged continuous curve. The large shape is the "
       "same in all three.")


@figure("p4-bmc-opening", size=(FULL, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def opening(*panels):
    for c, n in zip(panels, (4, 8, 16)):
        c.axes(0, 1, -1.5, 1.5, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 1], over=0.13, zero="")
        b = PATH[::2 ** (16 - n)]
        c.curve(thin(np.linspace(0, 1, len(b)), b), color="series1", width=0.9 if n == 4 else 0.5)
        if n == 4:
            for k, y in enumerate(b):
                c.point((k / 16, float(y)), color="series1", r=0.9)
        c.caption = f"$n = {n}$"
