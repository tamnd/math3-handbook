"""C3, Chapter 9, fig:cit-smoothing. The error of Gauss-Seidel on the 5-point matrix of the 31 by 31 grid: a rough
start from a linear congruential generator, and the error after 10 sweeps, each scaled by its largest value.

The program checks that the first 10 sweeps divide the norm of the error by 10.0, and the next 100 sweeps only by
15.8."""

import numpy as np

from _cit import heat, lcg, sweep
from mhb.figlib import WIDE, figure

M = 31
E0 = lcg(M * M)
e = E0.copy()
zero = np.zeros(M * M)
norms = [np.linalg.norm(e)]
for k in range(110):
    sweep(e, zero, M, 1.0)
    norms.append(np.linalg.norm(e))
    if k == 9:
        E10 = e.copy()
assert round(norms[0] / norms[10], 1) == 10.0 and round(norms[10] / norms[110], 1) == 15.8

ALT = ("Two square heat maps of the 31 by 31 grid, blue for positive and orange for negative values. Left: the "
       "start, a speckle of unrelated values. Right: the error after 10 sweeps, a few large smooth patches, some "
       "positive and some negative.")


@figure("c3-cit-smoothing", size=(WIDE, 2.2), panels=2, alt=ALT)
def smoothing(*cs):
    for c, v, cap in zip(cs, (E0, E10), ("start", "after 10 sweeps")):
        heat(c, v.reshape(M, M), M, size=1.0)
        c.caption = cap
