"""N12, Chapter 8, fig:essp-weyl. Perturbations of finite rank keep the essential spectrum of the discrete Laplacian.

(A u)(n) = u(n + 1) + u(n - 1) on l^2(Z) has sigma(A) = [-2, 2]. For B = -2 delta_0, B = 3 delta_0 - 3 delta_10
and B = -delta_0 - delta_1 the essential spectrum of A + B is still [-2, 2]; the eigenvalues outside are -2 sqrt 2,
then two near +-sqrt 13, then -5/2. The program finds them as the eigenvalues outside [-2, 2] of the matrix of
A + B on {-300, ..., 300} and checks them against these values: v delta_0 alone gives sgn(v) (v^2 + 4)^(1/2),
from u(n) = z^|n| with v = 1/z - z.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M = 300
SITES = np.arange(-M, M + 1)


def outside(pot):
    d = np.array([pot.get(int(s), 0.0) for s in SITES])
    a = np.diag(d) + np.eye(len(SITES), k=1) + np.eye(len(SITES), k=-1)
    ev = np.linalg.eigvalsh(a)
    return [float(e) for e in ev if abs(e) > 2 + 1e-6]


ROWS = [("0", {}), ("-2\\delta_0", {0: -2.0}), ("3\\delta_0 - 3\\delta_{10}", {0: 3.0, 10: -3.0}),
        ("-\\delta_0 - \\delta_1", {0: -1.0, 1: -1.0})]
EIG = [outside(p) for _, p in ROWS]
assert EIG[0] == []
assert len(EIG[1]) == 1 and abs(EIG[1][0] + 2 * math.sqrt(2)) < 1e-10
assert len(EIG[2]) == 2 and abs(EIG[2][0] + math.sqrt(13)) < 1e-6 and abs(EIG[2][1] - math.sqrt(13)) < 1e-6
assert len(EIG[3]) == 1 and abs(EIG[3][0] + 2.5) < 1e-10

ALT = ("Four rows on an energy axis from -4 to 4, labelled by B = 0, -2 delta_0, 3 delta_0 - 3 delta_10 and "
       "-delta_0 - delta_1. Every row has a thick bar from -2 to 2. The first row has nothing else; the second a "
       "dot at -2.83; the third dots at -3.61 and 3.61; the fourth a dot at -2.5.")


@figure("n12-essp-weyl", size=(FULL, 1.6), aspect="auto", alt=ALT)
def weyl(c):
    c.axes(-4.2, 4.2, 0.4, 4.6, xlabel="\\lambda", ylabel="B", xticks=[-4, -2, 0, 2, 4], yticks=[4, 3, 2, 1],
           yticklabels=[r for r, _ in ROWS], origin=(-4.2, 0.4))
    for i, ev in enumerate(EIG):
        y = 4 - i
        c.segment((-4.2, y), (4.2, y), color="light", width=0.4)
        c.segment((-2, y), (2, y), color="series1", width=2.6)
        for e in ev:
            c.point((e, y), color="series2", r=1.8)
    c.label((-2 * math.sqrt(2), 3), "-2\\sqrt2", pos="above", size="scriptsize", color="series2")
    c.label((-math.sqrt(13), 2), "-\\sqrt{13}", pos="above", size="scriptsize", color="series2")
    c.label((math.sqrt(13), 2), "\\sqrt{13}", pos="above", size="scriptsize", color="series2")
    c.label((-2.5, 1), "-\\tfrac52", pos="above", size="scriptsize", color="series2")
