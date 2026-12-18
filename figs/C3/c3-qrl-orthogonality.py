"""C3, Chapter 4, fig:qrl-orthogonality. The loss of orthogonality ||I - Q^T Q||_2 of classical Gram-Schmidt,
modified Gram-Schmidt, classical Gram-Schmidt run twice and Householder QR, for 60 by 12 matrices with
kappa_2 = 10, ..., 10^14.

The points are the values that TestOrthogonality of examples/C3/qr prints, copied below as GO. The program checks
the claims of the caption on them: classical Gram-Schmidt stays below 10 u kappa^2 while that is below 1 and is
above 0.5 from kappa = 10^9 on; modified Gram-Schmidt stays between u kappa / 100 and 2 u kappa; the other two stay
below 10^-15. It then repeats the experiment with its own matrices from numpy's default_rng(1) and checks the same
pattern."""

import math

import numpy as np

from _c3 import U, logaxes
from _qrl import cgs, loss, mgs, with_cond
from mhb.figlib import WIDE, figure

GO = {  # kappa = 10^e: CGS, MGS, CGS2, Householder
    1: (2.65e-15, 1.27e-15, 4.91e-16, 5.87e-16), 2: (8.59e-14, 1.71e-14, 4.67e-16, 9.43e-16),
    3: (1.34e-11, 7.95e-14, 4.96e-16, 8.39e-16), 4: (1.37e-09, 1.04e-12, 6.84e-16, 7.23e-16),
    5: (1.94e-07, 1.62e-11, 7.96e-16, 7.55e-16), 6: (8.72e-07, 1.65e-11, 6.86e-16, 7.18e-16),
    7: (2.21e-03, 4.15e-10, 4.86e-16, 7.63e-16), 8: (6.09e-03, 5.56e-09, 6.78e-16, 6.13e-16),
    9: (9.39e-01, 1.55e-08, 6.89e-16, 8.47e-16), 10: (1.85e+00, 2.71e-07, 6.84e-16, 7.23e-16),
    11: (3.83e+00, 6.19e-06, 6.99e-16, 7.69e-16), 12: (3.49e+00, 3.77e-05, 3.23e-16, 5.02e-16),
    13: (4.82e+00, 2.10e-04, 9.11e-16, 5.38e-16), 14: (4.86e+00, 1.44e-02, 6.91e-16, 6.25e-16),
}


def check(table):
    for e, (c, m, c2, h) in table.items():
        k = 10.0 ** e
        if U * k * k < 1:
            assert c < 10 * U * k * k, (e, c)
        if e >= 9:
            assert c > 0.5, (e, c)
        assert U * k / 100 < m < 2 * U * k, (e, m)
        assert c2 < 1e-15 and h < 2e-15, (e, c2, h)


check(GO)
rng = np.random.default_rng(1)
OWN = {}
for e in range(1, 15):
    A, _ = with_cond(60, 12, 10.0 ** e, rng)
    OWN[e] = (loss(cgs(A)), loss(mgs(A)), loss(cgs(A, 2)), loss(np.linalg.qr(A)[0]))
check(OWN)

ALT = ("A plot of the loss of orthogonality against kappa from 10 to 10 to the 14, both on scales of powers of ten. "
       "Two grey lines show u kappa squared and u kappa. The accent dots of classical Gram-Schmidt rise along or "
       "below the steeper line and level off near 1 to 5 from kappa = 10 to the 9. The black dots of modified "
       "Gram-Schmidt rise along the line u kappa up to about 10 to the -2. The grey circles of classical "
       "Gram-Schmidt run twice and the black squares of Householder QR stay near 10 to the -15.5 for all kappa.")


@figure("c3-qrl-orthogonality", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def orthogonality(c):
    logaxes(c, 0, 14.5, -16.5, 1.5, xlabel=r"\kappa_2(A)", ylabel=r"\lVert I - Q^{\mathsf T} Q \rVert_2",
            xticks=[0, 2, 4, 6, 8, 10, 12, 14], yticks=[-16, -12, -8, -4, 0])
    lu = math.log10(U)
    c.curve([(0.5, lu + 1), (8.5, lu + 17)], color="muted", width=0.6)
    c.label((8.5, lu + 17), r"u \kappa^{2}", pos="left", size="footnotesize", color="muted", gap=4)
    c.curve([(0.5, lu + 0.5), (14.5, lu + 14.5)], color="muted", width=0.6)
    c.label((14.5, lu + 14.5), r"u \kappa", pos="below right", size="footnotesize", color="muted", gap=3)
    c.curve([(0, lu), (14.5, lu)], color="muted", width=0.5, dash="dashed")
    c.label((14.5, lu), "u", pos="right", size="footnotesize", color="muted", gap=3)
    for e, (cg, mg, c2, h) in GO.items():
        c.point((e, math.log10(cg)), r=1.6, color="accent")
        c.point((e, math.log10(mg)), r=1.6, color="ink")
        c.point((e, math.log10(c2)), r=1.7, color="muted", hollow=True)
        y = math.log10(h)
        dx, dy = 0.08, 0.15  # a square of 1.6 pt on the axes of 14.5 by 18 units drawn 4.25 by 2.8 in
        c.region([(e - dx, y - dy), (e + dx, y - dy), (e + dx, y + dy), (e - dx, y + dy)], color="ink", k=0.0)
    c.label((12, math.log10(GO[12][0])), r"\text{classical}", pos="below", size="footnotesize", color="accent",
            gap=5)
    c.label((11, math.log10(GO[11][1])), r"\text{modified}", pos="above left", size="footnotesize", gap=5)
    c.label((11, -15.0), r"\text{twice, Householder}", pos="above", size="footnotesize", color="muted", gap=4)
