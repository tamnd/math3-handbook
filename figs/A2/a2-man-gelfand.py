"""A2, Chapter 13, fig:man-gelfand. The powers of a matrix that is not normal grow before they decay.

A = [[0.9, 2], [0, 0.8]] has rho(A) = 0.9 and |A|_2 = 2.31. Panel (a): |A^k|_2 for k = 0, ..., 60 against rho^k.
The norm grows to 5.42 at k = 6 and then falls like 0.9^k. Panel (b): |A^k|_2^(1/k) for k = 1, ..., 80, which tends to
rho(A) = 0.9 by Gelfand's formula, from above and slowly: it is 1.04 at k = 20 and 0.934 at k = 80. The program checks
these numbers.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

A = np.array([[0.9, 2.0], [0.0, 0.8]])
RHO = 0.9
N = [np.linalg.norm(np.linalg.matrix_power(A, k), 2) for k in range(81)]
PEAK = int(np.argmax(N))
assert PEAK == 6 and abs(N[6] - 5.42) < 0.01 and abs(N[1] - 2.314) < 1e-3
ROOT = [N[k] ** (1 / k) for k in range(1, 81)]
assert abs(ROOT[19] - 1.04) < 0.005 and abs(ROOT[79] - 0.934) < 0.001
assert all(r > RHO for r in ROOT) and all(ROOT[i + 1] < ROOT[i] for i in range(79))

ALT = ("Two plots against k. Left: the norm of A to the power k rises from 1 to a peak of about 5.4 at k = 6 and "
       "then decays towards 0 by k = 60, while the dashed curve 0.9 to the power k decays from the start. Right: the "
       "k-th root of the norm starts at 2.3 for k = 1 and falls slowly towards the dashed line at height 0.9.")


@figure("a2-man-gelfand", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def gelfand(a, b):
    a.axes(0, 60, 0, 6, xlabel="k", ylabel="", xticks=[0, 20, 40, 60], yticks=[0, 2, 4, 6], over=0.5, zero="")
    a.polyline([(k, N[k]) for k in range(61)], color="accent", width=style.CURVE)
    a.polyline([(k, RHO ** k) for k in range(61)], color="muted", width=style.VECTOR, dash="dashed")
    a.label((PEAK, N[PEAK]), r"\lVert A^k \rVert_2", pos="above right", size="footnotesize")
    a.label((22, 0.9 ** 22), r"\rho(A)^k", pos="above right", size="footnotesize", gap=3)
    b.axes(0, 80, 0, 2.5, xlabel="k", ylabel="", xticks=[0, 20, 40, 60, 80], yticks=[0, 0.9, 2],
           yticklabels=["0", "0.9", "2"], over=0.25, zero="")
    b.polyline([(k, ROOT[k - 1]) for k in range(1, 81)], color="accent", width=style.CURVE)
    b.segment((0, RHO), (80, RHO), color="muted", width=style.VECTOR, dash="dashed")
    b.label((8, ROOT[7]), r"\lVert A^k \rVert_2^{1/k}", pos="above right", size="footnotesize")
    a.caption = r"$\lVert A^k \rVert_2$ and $\rho(A)^k$"
    b.caption = r"$\lVert A^k \rVert_2^{1/k} \to \rho(A)$"
