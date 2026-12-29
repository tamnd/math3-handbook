"""C17, Chapter 10, fig:hpbl-roots. The eigenvalues of (s, 1/2, 1) for P = det(z I + x A + y B), e = (0, 0, 1).

P(x - t e) = det((z - t) I + x A + y B), so the eigenvalues are z + mu_j, where mu_j are the eigenvalues of
x A + y B. At z = 1, y = 1/2 they are 1 + mu_j(s A + B/2). Two of them never vanish; lambda_4 vanishes at about
-0.770 and 0.813 (the inner oval) and lambda_3 at about -5.04 and 3.00 (the outer oval). All four are positive
exactly for s between the zeros of lambda_4 (shaded band). The vertical axis is drawn at the scale K = 0.35.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[3, 0, 1, 0], [0, -3, 0, 0], [1, 0, 1, 0], [0, 0, 0, -1]]) / 3
B = np.array([[0, 3, 0, 0], [3, 0, 0, 1], [0, 0, 0, 1], [0, 1, 1, 0]]) / 3
S0, S1 = -6.0, 4.0
K = 0.35


def lam(s):
    return 1 + np.linalg.eigvalsh(s * A + B / 2)[::-1]


def zero(j, lo, hi):
    flo = lam(lo)[j]
    for _ in range(80):
        mid = (lo + hi) / 2
        if (lam(mid)[j] > 0) == (flo > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


SS = np.linspace(S0, S1, 401)
L = np.array([lam(s) for s in SS])
assert (L[:, 0] > 0).all() and (L[:, 1] > 0).all()
Z4 = [zero(3, -2.0, 0.0), zero(3, 0.0, 2.0)]
Z3 = [zero(2, -5.9, -2.0), zero(2, 2.0, 3.9)]
for z in Z4 + Z3:
    assert abs(np.linalg.det(np.eye(4) + z * A + B / 2)) < 1e-9
assert abs(Z4[0] + 0.770) < 0.01 and abs(Z4[1] - 0.813) < 0.01
POS = SS[(L > 0).all(axis=1)]
assert Z4[0] - 0.03 < POS.min() and POS.max() < Z4[1] + 0.03
assert -7.5 < L.min() and L.max() < 7.5
YMIN, YMAX = K * L.min(), K * L.max()

ALT = ("Graphs of four functions of s on the interval from minus 6 to 4. The top two stay positive. The third one "
       "crosses zero at about minus 5 and 3, the lowest one at about minus 0.77 and 0.81. A shaded vertical band "
       "between minus 0.77 and 0.81 marks where all four are positive. The four zeros are marked on the s axis.")


@figure("c17-hpbl-roots", size=(FULL, 2.8), alt=ALT)
def roots(a):
    a.view(S0 - 0.6, S1 + 1.2, YMIN - 0.4, YMAX + 0.6)
    a.region([(Z4[0], YMIN), (Z4[1], YMIN), (Z4[1], YMAX), (Z4[0], YMAX)], color="accent", k=0.9)
    a.axes(S0, S1, YMIN, YMAX, xlabel="", ylabel="", xticks=(), yticks=(), over=0.3)
    for j in range(4):
        a.path(list(zip(SS, K * L[:, j])), color="accent" if j == 3 else "ink", width=1.1)
        a.label((S1, K * L[-1, j]), "\\lambda_%d" % (j + 1), pos="right", gap=3)
    a.label((S1 + 0.3, 0), "s", pos="above right", gap=2)
    for z in Z4 + Z3:
        a.point((z, 0))
