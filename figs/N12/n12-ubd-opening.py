"""N12, Chapter 1, fig:ubd-opening. The quotients ||P_m Q_m^n - Q_m^n P_m|| / ||Q_m^{n-1}|| for the truncations of
momentum and position to the first m Hermite functions, m = 10 and m = 20.

B is the m x m matrix with sqrt(1), ..., sqrt(m - 1) below the diagonal, Q_m = (B + B^T)/sqrt 2 and
P_m = i (B - B^T)/sqrt 2, as in ex:ubd-truncation. The program checks that
P_m Q_m - Q_m P_m = -i diag(1, ..., 1, 1 - m), that the first quotient is m - 1, that every quotient stays below
2 ||P_m|| ||Q_m||, and that this bound is 23.6 for m = 10 and 58.0 for m = 20.
"""

import numpy as np

from mhb.figlib import FULL, figure

MS = (10, 20)
NS = range(1, 31)


def mats(m):
    b = np.diag(np.sqrt(np.arange(1, m)), -1)
    return 1j * (b - b.T) / np.sqrt(2), (b + b.T) / np.sqrt(2)


def norm(a):
    return np.linalg.norm(a, 2)


QUOT, BOUND = {}, {}
for m in MS:
    p, q = mats(m)
    d = np.ones(m)
    d[-1] = 1 - m
    assert np.allclose(p @ q - q @ p, -1j * np.diag(d))
    BOUND[m] = 2 * norm(p) * norm(q)
    QUOT[m] = []
    for n in NS:
        qn, qn1 = np.linalg.matrix_power(q, n), np.linalg.matrix_power(q, n - 1)
        QUOT[m].append(norm(p @ qn - qn @ p) / norm(qn1))
    assert abs(QUOT[m][0] - (m - 1)) < 1e-9
    assert max(QUOT[m]) < BOUND[m]
assert [round(BOUND[m], 1) for m in MS] == [23.6, 58.0]
assert max(QUOT[10]) < 10 and max(QUOT[20]) < 20   # far below n for large n

ALT = ("A plot against n from 1 to 30. A thin line rises as y = n. Two rows of dots, for m = 10 and m = 20, start "
       "at 9 and 19 and then settle near 6 and near 11, so they fall far below the line. Dashed horizontal lines at "
       "23.6 and 58.0 mark the bounds 2 ||P_m|| ||Q_m||, and each row of dots stays below its line.")


@figure("n12-ubd-opening", size=(FULL * 0.95, 2.3), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 31, 0, 62, xlabel="n", ylabel="", xticks=[1, 5, 10, 15, 20, 25, 30], yticks=[10, 20, 30, 40, 50, 60],
           over=1.0)
    c.segment((0, 0), (31, 31), color="ink", width=0.5)
    c.label((29, 29), "y = n", pos="above left", size="scriptsize")
    for i, m in enumerate(MS):
        col = f"series{i + 1}"
        c.segment((0, BOUND[m]), (31, BOUND[m]), color=col, width=0.7, dash="dashed")
        c.label((1, BOUND[m]), f"2\\lVert P_{{{m}}} \\rVert \\lVert Q_{{{m}}} \\rVert", pos="above right",
                size="scriptsize", color=col, gap=2)
        for n, v in zip(NS, QUOT[m]):
            c.point((n, v), color=col, r=1.2)
        c.label((30, QUOT[m][-1]), f"m = {m}", pos="right", size="scriptsize", color=col, gap=4)
