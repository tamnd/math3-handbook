"""N7, Chapter 10, fig:cst-eigenvalues. The eigenvalues 1/(n^2 pi^2) of the operator K of the string.

K is the integral operator on L^2[0, 1] with the kernel min(x, y) - xy. The program checks the first four values
against the largest eigenvalues of the matrix of the kernel at the midpoints of 400 cells, times 1/400, and checks
that the values decrease to 0.
"""

import math

import numpy as np

from mhb.figlib import figure

N = 400
XS = (np.arange(N) + 0.5) / N
KMAT = (np.minimum.outer(XS, XS) - np.outer(XS, XS)) / N
TOP = np.sort(np.linalg.eigvalsh(KMAT))[::-1]
MU = [1 / (n * n * math.pi ** 2) for n in range(1, 13)]
assert all(abs(TOP[n] - MU[n]) < 1e-4 for n in range(4))
assert all(a > b > 0 for a, b in zip(MU, MU[1:]))

ALT = ("A horizontal number line from 0 to a little more than 0.1. A dot sits at 0 and twelve dots sit at the "
       "values 1/(n^2 pi^2): the first at about 0.101, labelled mu_1, the second at about 0.025, labelled mu_2, the "
       "third at about 0.011, labelled mu_3, and the others close together near 0.")


@figure("n7-cst-eigenvalues", size=(3.8, 0.8), aspect="auto", alt=ALT)
def eigenvalues(c):
    c.view(-0.006, 0.112, -0.5, 0.6)
    c.segment((-0.004, 0), (0.11, 0), color="ink", width=0.5, arrow="->")
    for x in (0, 0.05, 0.1):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), f"{x:g}", pos="below", size="footnotesize", gap=3)
    c.point((0, 0), color="ink", r=1.2, hollow=True)
    for mu in MU:
        c.point((mu, 0), color="accent", r=1.3)
    for n in range(3):
        c.label((MU[n], 0), rf"\mu_{n + 1}", pos="above", size="scriptsize", gap=3)
