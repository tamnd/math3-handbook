"""P4, Chapter 4, fig:mixt-spectrum. The eigenvalues of the lazy walks on the cycle and on the hypercube.

The program computes the eigenvalues of the matrix of the cycle and compares them with the formula.
"""

import math

import numpy as np
from _mixt import lazy_cycle

from mhb.figlib import FULL, figure

N, M = 20, 8
CYCLE = [(1 + math.cos(2 * math.pi * k / N)) / 2 for k in range(N // 2 + 1)]
full = sorted((1 + math.cos(2 * math.pi * k / N)) / 2 for k in range(N))
assert np.allclose(np.linalg.eigvalsh(lazy_cycle(N)), full)
CUBE = [1 - k / M for k in range(M + 1)]
MULT = [math.comb(M, k) for k in range(M + 1)]
assert sum(MULT) == 2 ** M
assert f"{1 - CYCLE[1]:.4f}" == "0.0245"

ALT = ("Two rows of bars over the interval from 0 to 1. The upper row has the 11 different eigenvalues of the lazy "
       "walk on the cycle of 20 states, crowded near 0 and near 1, with the gap 0.0245 at the right end. The lower "
       "row has the 9 eigenvalues of the lazy walk on the hypercube of dimension 8, equally spaced with the gap one "
       "eighth. The height of a bar shows the multiplicity.")


@figure("p4-mixt-spectrum", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def spectrum(a, b):
    a.axes(0, 1, 0, 2, xlabel=r"\lambda", ylabel=r"\text{multiplicity}", xticks=[0, 0.5, 1],
           xticklabels=["0", r"\frac12", "1"], yticks=[1, 2], over=0.1, zero="")
    for k, x in enumerate(CYCLE):
        a.path([(x, 0), (x, 1 if k in (0, N // 2) else 2)], color="series1", width=1.6)
    a.caption = r"cycle of $20$ states"
    b.axes(0, 1, 0, 70, xlabel=r"\lambda", ylabel=r"\text{multiplicity}", xticks=[0, 0.5, 0.875, 1],
           xticklabels=["0", r"\frac12", r"\frac78", "1"], yticks=[28, 70], over=0.1, zero="")
    for x, m in zip(CUBE, MULT):
        b.path([(x, 0), (x, m)], color="series2", width=1.6)
    b.caption = r"hypercube of dimension $8$"
