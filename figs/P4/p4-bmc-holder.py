"""P4, Chapter 10, fig:bmc-holder. The dyadic Hoelder quotient K_n(gamma) of one path with 2^20 steps.

K_n(gamma) is the largest 2^(j gamma) M_j for j <= n, with M_j the largest step on the grid of mesh 2^-j. The program
checks the numbers of the caption.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bmc import max_steps, walk

M = max_steps(walk(2, 20))
J = np.arange(21)
K = {g: np.maximum.accumulate(2.0 ** (g * J) * M) for g in (0.4, 0.5, 0.6)}
assert np.ptp(K[0.4][3:]) == 0 and abs(K[0.4][20] - 2.38) < 5e-3 and K[0.4][2] < K[0.4][3]
assert abs(K[0.5][4] - 2.93) < 5e-3 and abs(K[0.5][20] - 5.59) < 5e-3
assert abs(K[0.6][4] - 3.61) < 5e-3 and abs(K[0.6][20] - 22.38) < 5e-3

ALT = ("Three curves of dots against the level n from 0 to 20. The curve for the order 0.4 rises to 2.4 at n = 3 and then "
       "stays flat. The one for 0.5 rises slowly to 5.6. The one for 0.6 rises faster and faster to 22.4.")


@figure("p4-bmc-holder", size=(FULL, 2.1), aspect="auto", alt=ALT)
def holder(c):
    c.axes(0, 20, 0, 24, xlabel="n", ylabel=r"K_n(\gamma)", xticks=[4, 8, 12, 16, 20], yticks=[5, 10, 15, 20], over=0.6)
    for (g, k), col, dy in zip(K.items(), ("series1", "series2", "series3"), (-0.2, 0.4, 0)):
        c.path([(int(n), float(v)) for n, v in zip(J, k)], color=col, width=1.0)
        for n, v in zip(J, k):
            c.point((int(n), float(v)), color=col, r=1.2)
        c.label((20.2, float(k[-1]) + dy), rf"\gamma = {g}", pos="right", size="footnotesize", color=col)
