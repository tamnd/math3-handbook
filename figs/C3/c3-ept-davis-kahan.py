"""C3, Chapter 6, fig:ept-davis-kahan. (a) A = diag(0, 1, 1.5, 2, 2.5, 3). For 40 sizes eta from 10^{-4} to
10^{-0.5}, E = F + F^T with F from lcg(36, 100 + j), scaled to ||E||_2 = eta. The program measures the sine of the
angle between e_1 and the eigenvector of A + E for its smallest eigenvalue mu, and checks the sin theta theorem
sin theta <= eta / delta with delta = 1 - mu, the distance from mu to the other eigenvalues of A. The measured sine
lies between 0.13 and 0.63 times the bound. (b) A = diag(1, 1.001, 3, 4, 5, 6), with the same E scaled to 40 sizes
from 10^{-6} to 10^{-1}. Once eta passes the gap 0.001, the eigenvector for the eigenvalue near 1 turns by a large
angle (sine above 0.3 for some eta <= 10^{-2}), while the sine for the plane of the two eigenvectors near 1 stays
below eta / delta with delta about 2."""

import math

import numpy as np

from _c3 import logaxes
from _ept import lcg_matrix
from mhb.figlib import WIDE, figure


def sym(j, eta):
    F = lcg_matrix(6, 6, 100 + j)
    E = F + F.T
    return E * eta / np.linalg.norm(E, 2)


A = np.diag([0, 1, 1.5, 2, 2.5, 3.0])
PTS = []
for j, eta in enumerate(10 ** np.linspace(-4, -0.5, 40)):
    w, X = np.linalg.eigh(A + sym(j, eta))
    s = math.sqrt(max(0.0, 1 - X[0, 0] ** 2))
    bound = eta / (1 - w[0])
    assert s <= bound
    PTS.append((bound, s))
RATIO = [s / b for b, s in PTS]
assert 0.13 < min(RATIO) and max(RATIO) < 0.63

B = np.diag([1, 1.001, 3, 4, 5, 6.0])
VEC, PLANE, BND = [], [], []
for j, eta in enumerate(10 ** np.linspace(-6, -1, 40)):
    w, X = np.linalg.eigh(B + sym(j, eta))
    VEC.append((eta, math.sqrt(max(1e-300, 1 - X[0, 0] ** 2))))
    PLANE.append((eta, np.linalg.norm(X[2:, :2], 2)))
    delta = 3 - w[1]
    assert PLANE[-1][1] <= eta / delta and 1.9 < delta < 2.1
assert max(s for eta, s in VEC if eta <= 1e-2) > 0.3
LATE = [s for eta, s in VEC if eta > 1e-3]
assert 0.025 < min(LATE) < 0.035 and 0.99 < max(LATE) <= 1
assert all(0.1 * eta <= s <= eta / 3 for eta, s in PLANE)

ALT = ("Two panels on log-log axes. (a) Forty accent dots, the measured sine of the angle of the eigenvector "
       "against the bound eta over delta from 10^{-4} to 0.3. All lie below the dashed diagonal where the sine "
       "equals the bound, by a factor between 0.13 and 0.63. (b) Against eta from 10^{-6} to 10^{-1}, the sine for "
       "the single eigenvector (accent) rises with eta. It scatters between 0.03 and 1 once eta passes 10^{-3}. "
       "The sine for the plane (black) stays between a tenth and a third of eta, below the bound eta/2.")


def lg(v):
    return math.log10(max(v, 1e-9))


@figure("c3-ept-davis-kahan", size=(WIDE, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def davis_kahan(a, b):
    logaxes(a, -4.5, 0, -5.5, 0, xlabel=r"\eta / \delta", ylabel=r"\sin \theta", xticks=[-4, -3, -2, -1, 0],
            yticks=[-5, -4, -3, -2, -1, 0], over=0.3)
    a.polyline([(-4.5, -4.5), (0, 0)], color="muted", width=0.7, dash="dashed")
    for bd, s in PTS:
        a.point((lg(bd), lg(s)), r=1.0, color="accent")
    logaxes(b, -6.5, -1, -7.5, 0, xlabel=r"\eta", ylabel=r"\sin \theta", xticks=[-6, -4, -2],
            yticks=[-6, -4, -2, 0], over=0.3)
    b.polyline([(lg(e), lg(s)) for e, s in VEC], color="accent", width=0.9)
    b.polyline([(lg(e), lg(s)) for e, s in PLANE], color="ink", width=0.9)
    b.label((-6.3, -0.5), r"\text{one vector}", pos="right", size="footnotesize")
    b.label((-3, -4.2), r"\text{plane}", pos="below right", size="footnotesize")
