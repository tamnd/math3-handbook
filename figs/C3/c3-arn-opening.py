"""C3, Chapter 10, fig:arn-opening. The Ritz values of the first k steps of Lanczos for the 5-point matrix of the
100 by 100 grid (n = 10 000), from the start vector of the linear congruential generator, for k = 1, ..., 30.

The spectrum fills [0.0019, 7.9981]. The program checks that after 30 steps the largest Ritz value is 7.9855, 0.0126
below the largest eigenvalue, and the smallest is 0.0111 above the smallest eigenvalue, while 30 steps of the power
method from the same vector leave the Rayleigh quotient 0.142 below the largest eigenvalue. The Go test
TestLaplacianOpening checks the same numbers."""

import numpy as np

from _arn import grid_eigs, grid_op, lanczos, lcg, ritz
from mhb.figlib import WIDE, figure

M, K = 100, 30
EV = grid_eigs(M)
ALPHA, BETA, _ = lanczos(grid_op(M), lcg(M * M), K)
RITZ = [ritz(ALPHA, BETA, k) for k in range(1, K + 1)]
assert round(EV[0], 4) == 0.0019 and round(EV[-1], 4) == 7.9981
assert round(RITZ[-1][-1], 4) == 7.9855 and round(EV[-1] - RITZ[-1][-1], 4) == 0.0126
assert round(RITZ[-1][0] - EV[0], 4) == 0.0111
x = lcg(M * M)
for _ in range(K):
    y = grid_op(M)(x)
    rq = x @ y / (x @ x)
    x = y / np.linalg.norm(y)
POWER = EV[-1] - rq
assert round(POWER, 3) == 0.142

ALT = ("The Ritz values of Lanczos as dots, with the step k from 1 to 30 across and the value from 0 to 8 up. At "
       "step k there are k dots. The dots fan out from near 4 at step 1: the top and bottom dots move quickly to the "
       "ends of the spectrum, 0 and 8, marked by a bar on the right, while the dots in the middle stay spread out. A "
       "hollow dot just right of step 30 marks the Rayleigh quotient of 30 power steps, visibly lower than the top "
       "Ritz value.")


@figure("c3-arn-opening", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 31, 0, 8.2, xlabel="k", ylabel=r"\theta", xticks=[1, 10, 20, 30], yticks=[0, 2, 4, 6, 8],
           origin=(0, 0), zero="0", grid=False, over=0.4)
    for k, th in enumerate(RITZ, start=1):
        for t in th:
            c.point((k, t), r=0.9, color="accent")
    c.segment((34, EV[0]), (34, EV[-1]), color="muted", width=2.2)
    c.label((34, EV[-1]), r"\lambda_{\max}", pos="right", size="footnotesize", gap=3)
    c.label((34, EV[0]), r"\lambda_{\min}", pos="right", size="footnotesize", gap=3)
    c.point((K + 1, EV[-1] - POWER), r=1.6, color="ink", hollow=True)
    c.label((K + 1, EV[-1] - POWER), r"\text{power}", pos="above", size="footnotesize", gap=3)
