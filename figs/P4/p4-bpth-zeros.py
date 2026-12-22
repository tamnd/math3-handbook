"""P4, Chapter 11, fig:bpth-zeros. A path and the grid intervals on which its sign changes.

The path has 2^20 steps. For the meshes 2^-4, 2^-8, 2^-12 and 2^-16 the program finds the intervals [k h, (k+1) h],
k >= 1, whose end values have different signs. It checks the counts of the caption.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bpth import changes, thin, walk

PATH = walk(4, 20)
LEVELS = (4, 8, 12, 16)
SETS = {j: changes(PATH, j) for j in LEVELS}
assert [len(SETS[j]) for j in LEVELS] == [4, 18, 84, 334]
assert -0.6 < PATH.min() and PATH.max() < 1.2
THIN = 0.0012

ALT = ("A random path over the times from 0 to 1, with a line at the height 0. Below it are four rows of marks for the "
       "meshes 2 to the powers -4, -8, -12 and -16. The first row has four broad bars. In the lower rows the marks are "
       "narrower, and they stand in groups with long gaps between them.")


@figure("p4-bpth-zeros", size=(FULL, 2.6), aspect="auto", alt=ALT)
def zeros(c):
    c.axes(0, 1, -1.8, 1.2, xlabel="t", ylabel="B_t", xticks=[], yticks=[-0.5, 0.5, 1], over=0.04, zero="0")
    c.curve(thin(np.linspace(0, 1, len(PATH)), PATH, 600), color="series1", width=0.5)
    for i, j in enumerate(LEVELS):
        y = -0.85 - 0.25 * i
        h = 2.0 ** -j
        last = -1.0
        for k in SETS[j]:
            lo, hi = float(k * h), float(max((k + 1) * h, k * h + THIN))
            if lo < last:
                continue
            last = lo + THIN / 2 if j > 8 else lo
            c.polygon([(round(x, 5), y + d) for x, d in ((lo, -0.08), (hi, -0.08), (hi, 0.08), (lo, 0.08))],
                      fill="series2", color="series2", width=0.1)
        c.label((1.01, y), rf"2^{{-{j}}}", pos="right", size="footnotesize")
