"""C1, Chapter 4, fig:bap-legendre. The Legendre polynomials P_0, ..., P_5 on [-1, 1].

They are computed by the recurrence (k + 1) P_(k+1) = (2k + 1) x P_k - k P_(k-1) of Section 4.2, as in the Go
package. The program checks P_k(1) = 1, P_k(-1) = (-1)^k, the orthogonality integrals (to 1e-6 with the trapezoidal
rule on 20001 points) and that P_k has k zeros in (-1, 1).
"""

import numpy as np

from mhb.figlib import FULL, figure, style

T = np.linspace(-1, 1, 20000)
IDX = list(range(0, 20000, 125)) + [19999]
P = [np.ones_like(T), T.copy()]
for k in range(1, 5):
    P.append(((2 * k + 1) * T * P[k] - k * P[k - 1]) / (k + 1))
for k in range(6):
    assert abs(P[k][-1] - 1) < 1e-14 and abs(P[k][0] - (-1) ** k) < 1e-14
    assert int(np.sum(P[k][:-1] * P[k][1:] < 0)) == k
    for j in range(k):
        assert abs(np.trapezoid(P[k] * P[j], T)) < 1e-6
    assert abs(np.trapezoid(P[k] * P[k], T) - 2 / (2 * k + 1)) < 1e-6

ALT = ("A plot over x from -1 to 1 of six polynomial curves, all equal to 1 at x = 1. The constant P_0 is a "
       "horizontal line at 1 and P_1 is the diagonal. The curve P_k crosses zero k times and wiggles between -1 "
       "and 1; P_5 is drawn in the accent colour.")


@figure("c1-bap-legendre", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def legendre(c):
    c.axes(-1, 1, -1, 1, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-1, 0, 1], origin=(-1, -1),
           zero="", over=0.06, grid=True)
    for k in range(6):
        c.curve([(float(t), float(p)) for t, p in zip(T[IDX], P[k][IDX])],
                color="accent" if k == 5 else "ink", width=style.CURVE if k == 5 else style.VECTOR)
    c.label((1, 1), r"P_k(1) = 1", pos="right", size="footnotesize")
    c.label((-0.93, float(P[5][700])), r"P_5", pos="left", size="footnotesize", color="accent", halo=True)
