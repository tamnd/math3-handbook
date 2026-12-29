"""C17, Chapter 10, fig:hpbl-garding. Step 2 of the proof of Garding's theorem, for p = det on 3 x 3 symmetric
matrices and e = I.

x = diag(2, 1/2, -1), so lambda(x) = (2, 1/2, -1); a = [[1.3, .2, .1], [.2, .5, .1], [.1, .1, .7]] is positive
definite; s = 0.6; a_tau = (1 - tau) I + tau a. The roots of g_tau(t) = det(x + i s I - t a_tau) are the
eigenvalues of a_tau^{-1} (x + i s I). For tau = 0 they are lambda_j + i s. The paths for tau in [0, 1] stay in the
upper half-plane (asserted). The dashed lines join lambda_j to lambda_j + i s: as s goes to 0 the start points come
down to the real axis.
"""

import numpy as np

from mhb.figlib import FULL, figure

X = np.diag([2.0, 0.5, -1.0])
A = np.array([[1.3, 0.2, 0.1], [0.2, 0.5, 0.1], [0.1, 0.1, 0.7]])
S = 0.6
assert np.linalg.eigvalsh(A).min() > 0


def roots(tau):
    at = (1 - tau) * np.eye(3) + tau * A
    return sorted(np.linalg.eigvals(np.linalg.solve(at, X + 1j * S * np.eye(3))), key=lambda z: -z.real)


TAUS = np.linspace(0, 1, 101)
R = [roots(t) for t in TAUS]
for r in R:
    assert min(z.imag for z in r) > 0.4
    assert len({round(z.real, 6) for z in r}) == 3
LAM = [2.0, 0.5, -1.0]
for z, l in zip(R[0], LAM):
    assert abs(z - (l + 1j * S)) < 1e-12
PATHS = [[(r[j].real, r[j].imag) for r in R] for j in range(3)]
for path in PATHS:
    for x, y in path:
        assert -2.3 < x < 2.4 and 0 < y < 1.7

ALT = ("The complex plane with three paths above the real axis. Each path starts at a dot at height 0.6 above one "
       "of the real numbers 2, 0.5 and minus 1, which are marked on the axis and joined to the dots by dashed "
       "vertical lines. The paths end at other points of the upper half-plane and never reach the real axis.")


@figure("c17-hpbl-garding", size=(FULL, 2.2), alt=ALT)
def garding(a):
    a.view(-2.6, 2.9, -0.45, 1.9)
    a.axes(-2.4, 2.5, -0.2, 1.7, xlabel="\\operatorname{Re}", ylabel="\\operatorname{Im}", xticks=(),
           yticks=(), over=0.15)
    for j, path in enumerate(PATHS):
        a.segment((LAM[j], 0), (LAM[j], S), color="muted", width=0.5, dash="dashed")
        a.path(path, color="accent", width=1.2, arrow="->")
        a.point((LAM[j], S))
        a.point((LAM[j], 0), "\\lambda_%d" % (j + 1), pos="below", hollow=True)
    a.label((LAM[0], S), "\\lambda_1 + i s", pos="above right", halo=True)
