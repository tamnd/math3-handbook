"""C3, Chapter 10, fig:arn-nonsymmetric. Arnoldi for the Grcar matrix of order 100 (1 on the diagonal and on the
three superdiagonals, -1 on the subdiagonal), a nonnormal matrix, from the start vector of the linear congruential
generator. The figure shows in the complex plane the boundary of the field of values W(A), the eigenvalues, and the
Ritz values after k = 20 and k = 40 steps.

The boundary is traced by support points: for each angle t the top eigenvector u of the Hermitian part of
e^{it} A gives the point u* A u. The program checks that every Ritz value lies in W(A), that the eigenvalues have
real parts between 0.07 and 1.68, that W(A) reaches 2.99 on the real axis, and that at k = 40 the Ritz value
nearest to an eigenvalue is still 0.058 away from it."""

import numpy as np

from _arn import arnoldi, lcg
from mhb.figlib import WIDE, figure

N = 100
A = np.eye(N) - np.eye(N, k=-1) + np.eye(N, k=1) + np.eye(N, k=2) + np.eye(N, k=3)
EV = np.linalg.eigvals(A)
assert round(EV.real.min(), 2) == 0.07 and round(EV.real.max(), 2) == 1.68
ANG = np.linspace(0, 2 * np.pi, 361)
SUP = []
for t in ANG:
    M = np.exp(1j * t) * A
    w, U = np.linalg.eigh((M + M.conj().T) / 2)
    u = U[:, -1]
    SUP.append((complex(u.conj() @ A @ u), w[-1]))
assert round(max(p.real for p, _ in SUP), 2) == 2.99
RITZ = {}
for k in (20, 40):
    _, H = arnoldi(lambda x: A @ x, lcg(N), k)
    RITZ[k] = np.linalg.eigvals(H[:k, :k])
    assert all((np.exp(1j * t) * z).real <= s + 1e-12 for z in RITZ[k] for t, (_, s) in zip(ANG, SUP))
assert round(min(np.min(np.abs(z - EV)) for z in RITZ[40]), 3) == 0.058

ALT = ("The complex plane from about -0.7 to 3 across and -3.2 to 3.2 up. A closed convex curve, the boundary of the "
       "field of values, surrounds everything. The eigenvalues form a curve of dots shaped like a sideways bracket "
       "from about 0.07 to 1.7 across. Most of the Ritz values after 20 and 40 steps lie further out, near the "
       "boundary and well away from the eigenvalues; a few lie on the other side of the bracket, and one lies on it "
       "at the real axis.")


@figure("c3-arn-nonsymmetric", size=(WIDE, 3.0), alt=ALT)
def nonsymmetric(c):
    c.axes(-0.8, 3.35, -3.3, 3.3, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[0, 1, 2],
           yticks=[-3, -2, -1, 1, 2, 3], origin=(-0.8, 0), zero="", grid=False, over=0.25)
    # The Im axis stands left of W(A), so that its tick labels stay clear; the Re axis is drawn again over the fill.
    c.path([(-0.8, 0), (3.6, 0)], color="ink", width=0.5, arrow="->")
    c.path([(p.real, p.imag) for p, _ in SUP], color="ink", width=0.7, closed=True)
    c.region([(p.real, p.imag) for p, _ in SUP], color="accent", k=0.93)
    for z in EV:
        c.point((z.real, z.imag), r=1.0, color="ink")
    for k, col in ((20, "muted"), (40, "accent")):
        for z in RITZ[k]:
            c.point((z.real, z.imag), r=1.5, color=col, hollow=True)
    c.label((2.2, 2.6), "W(A)", pos="right", size="footnotesize", gap=2)
