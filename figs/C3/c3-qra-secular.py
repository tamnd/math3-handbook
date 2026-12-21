"""C3, Chapter 7, fig:qra-secular. The secular function f(lambda) = 1 + rho sum z_i^2 / (d_i - lambda) for
d = (1, 2, 3.5, 4.5), z = (0.5, 0.5, 0.5, 0.5) and rho = 1. The program finds the four roots by bisection and checks
that they interlace with the poles, d_i < lambda_i < d_{i+1}, that the last lies below d_4 + rho ||z||^2 = 5.5,
and that they are the eigenvalues of D + rho z z^T."""

import numpy as np

from _qra import secular, secular_roots
from mhb.figlib import WIDE, figure

D = np.array([1, 2, 3.5, 4.5])
Z = np.full(4, 0.5)
RHO = 1.0
ROOTS = secular_roots(D, Z, RHO)
assert np.allclose(ROOTS, np.linalg.eigvalsh(np.diag(D) + RHO * np.outer(Z, Z)), atol=1e-12)
assert all(D[i] < ROOTS[i] < (D[i + 1] if i < 3 else 5.5) for i in range(4))
assert [round(r, 2) for r in ROOTS] == [1.17, 2.23, 3.73, 4.87]
YM = 4.0

ALT = ("A graph over lambda from 0.5 to 6. Dashed vertical lines mark the poles at 1, 2, 3.5 and 4.5. Between two "
       "poles the curve rises from minus infinity to plus infinity and crosses zero once, at an accent dot. Right "
       "of the last pole it rises toward the level 1 and crosses zero at 4.87.")


def pieces(a, b):
    xs = np.linspace(a, b, 400)
    out, cur = [], []
    for x in xs:
        y = secular(D, Z, RHO, x)
        if abs(y) <= YM:
            cur.append((x, y))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


@figure("c3-qra-secular", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def sec(c):
    c.axes(0.5, 6.2, -YM, YM, xlabel=r"\lambda", ylabel=r"f(\lambda)", xticks=[1, 2, 3, 4, 5, 6],
           yticks=[-4, -2, 0, 2, 4], origin=(0.5, 0), zero="", grid=False, over=0.2,
           halo=["x1", "x2"])  # the dashed asymptotes at 1 and 2 run through these numbers
    c.polyline([(0.5, 0), (6.2, 0)], color="muted", width=0.4)
    c.polyline([(0.5, 1), (6.2, 1)], color="muted", width=0.4, dash="dotted")
    for d in D:
        c.polyline([(d, -YM), (d, YM)], color="ink", width=0.5, dash="dashed")
    ends = [0.5] + list(D) + [6.2]
    for a, b in zip(ends[:-1], ends[1:]):
        for p in pieces(a + 1e-3, b - 1e-3):
            c.curve(p, color="ink", width=1.0)
    for r in ROOTS:
        c.point((r, 0), r=1.7, color="accent")
