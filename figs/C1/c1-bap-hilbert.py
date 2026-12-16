"""C1, Chapter 4, fig:bap-hilbert. The condition number of the Hilbert matrix against n.

H_n has the entries 1/(i + j + 1), i, j = 0, ..., n - 1. Its inverse has integer entries with a closed form, so the
program computes kappa_2(H_n) = lambda_max(H_n) lambda_max(H_n^-1) without solving with H_n. It checks kappa_2(H_2)
= 19.28, that kappa_2(H_12) > 10^16, and that the ratio kappa_(n+1)/kappa_n lies between 25 and 34 = (1 + sqrt 2)^4
and grows with n.
"""

import math

import numpy as np

from _c1 import logaxes
from mhb.figlib import FULL, figure, style


def kappa(n):
    H = np.array([[1 / (i + j + 1) for j in range(n)] for i in range(n)])
    Hi = np.array([[(-1) ** (i + j) * (i + j + 1) * math.comb(n + i, n - j - 1) * math.comb(n + j, n - i - 1)
                    * math.comb(i + j, i) ** 2 for j in range(n)] for i in range(n)], float)
    return np.linalg.eigvalsh(H).max() * np.linalg.eigvalsh(Hi).max()


NS = list(range(1, 15))
K = {n: kappa(n) for n in NS}
R = [K[n + 1] / K[n] for n in NS[1:-1]]
assert abs(K[2] - 19.28) < 0.01 and K[12] > 1e16
assert all(25 < r < (1 + math.sqrt(2)) ** 4 for r in R) and all(R[i] < R[i + 1] for i in range(len(R) - 1))

ALT = ("A plot of the condition number of the Hilbert matrix against n from 1 to 14 on a scale of powers of ten "
       "from 1 to 10^20. The dots lie close to a straight line and pass 10^16, the inverse of the unit roundoff, "
       "at n = 12. A dashed horizontal line marks 10^16.")


@figure("c1-bap-hilbert", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def hilbert(c):
    logaxes(c, 0, 14, 0, 20, xlabel="n", xticks=[0, 2, 4, 6, 8, 10, 12, 14], yticks=[0, 4, 8, 12, 16, 20], xlog=False,
            xticklabels=["0", "2", "4", "6", "8", "10", "12", "14"], over=0.6)
    c.segment((0, 16), (14, 16), color="muted", width=style.CONSTR, dash="dashed")
    c.polyline([(n, math.log10(K[n])) for n in NS], color="muted", width=style.CONSTR)
    for n in NS:
        c.point((n, math.log10(K[n])), r=1.5, color="accent")
    c.label((0.3, 16), r"1/u", pos="above right", size="footnotesize")
