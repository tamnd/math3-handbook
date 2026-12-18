"""C3, Chapter 9, fig:cit-jacobi-spectrum. The 49 eigenvalues (cos k pi h + cos l pi h)/2 of the Jacobi matrix of
the 5-point matrix of the 7 by 7 grid, h = 1/8, as dots on the real line, one dot above another for an eigenvalue
of higher multiplicity.

The program checks the eigenvalues against those of the matrix I - A/4, that the set is symmetric about 0, that 0
has the multiplicity 7, and that the largest absolute value is cos(pi/8) = 0.924."""

import math
from collections import Counter

import numpy as np

from _cit import five_point, jacobi_eigs
from mhb.figlib import WIDE, figure

M = 7
EIG = jacobi_eigs(M)
NUM = sorted(np.linalg.eigvalsh(np.eye(M * M) - five_point(M) / 4))
assert max(abs(a - b) for a, b in zip(EIG, NUM)) < 1e-12
assert all(abs(a + b) < 1e-12 for a, b in zip(EIG, reversed(EIG)))
MULT = Counter(round(e, 9) for e in EIG)
assert MULT[0.0] == 7 and len(EIG) == 49
RHO = max(abs(e) for e in EIG)
assert abs(RHO - math.cos(math.pi / 8)) < 1e-12 and round(RHO, 3) == 0.924

ALT = ("Dots on a real line from -1 to 1. There are 49 dots in columns: one column of 7 dots at 0, shorter columns "
       "at other values, and single dots at the two ends, -0.924 and 0.924, which are marked. The picture is "
       "symmetric about 0.")


@figure("c3-cit-jacobi-spectrum", size=(WIDE, 1.5), aspect="auto", alt=ALT)
def spectrum(c):
    c.axes(-1.1, 1.1, 0, 7.8, xlabel=r"\mu", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[],
           xticklabels=["-1", "-0.5", "0", "0.5", "1"], origin=(0, 0), zero="", grid=False, over=0.05)
    for v, k in sorted(MULT.items()):
        for t in range(k):
            c.point((v, 0.6 + t), r=1.6, color="ink")
    for s in (-1, 1):
        c.segment((s * RHO, 0), (s * RHO, 2), color="accent", width=0.6, dash="dashed")
        c.label((s * RHO, 2), (r"-" if s < 0 else "") + r"\cos(\pi/8)", pos="above", size="footnotesize",
                color="accent", gap=2)
