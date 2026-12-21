"""G5, Chapter 11, fig:pdual-genus-two-form. The curves a_1, b_1, a_2, b_2 on the surface of genus 2 and the
matrix of its intersection form.

The surface is drawn as in fig:cup-genus-two: the outline of the union of two ellipses with centres (-+1.25, 0) and
half axes 1.35 and 0.95, two holes, and for each handle i the curve b_i, the ellipse with centre (c_i, -0.02) and
half axes 0.78 and 0.42 round the hole, and the curve a_i, a meridian of the tube below the hole, the ellipse with
centre (c_i, -0.55) and half axes 0.11 and 0.36, whose left half is hidden and dashed. The matrix in the basis
alpha_1, beta_1, alpha_2, beta_2 has two blocks [[0, 1], [-1, 0]] on the diagonal. The program checks that a_i
crosses b_i at one visible point, that the drawn a_i lies inside the outline and below the hole, that the
curves of different handles stay apart, and that the matrix is alternating with determinant 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

CX = (-1.25, 1.25)
T = np.linspace(0, 2 * math.pi, 721)


def ell(c, ax, ay, t=T):
    return np.stack([c[0] + ax * np.cos(t), c[1] + ay * np.sin(t)], axis=1)


def inside(p, c, ax, ay):
    return ((p[0] - c[0]) / ax) ** 2 + ((p[1] - c[1]) / ay) ** 2 < 1


OUT = []
for i, c in enumerate(CX):
    other = CX[1 - i]
    pts = ell((c, 0.0), 1.35, 0.95)
    keep = [not inside(p, (other, 0.0), 1.35, 0.95) for p in pts]
    OUT.append(pts[np.array(keep)])
BETA = [ell((c, -0.02), 0.78, 0.42) for c in CX]
ALPHA_FRONT = [ell((c, -0.55), 0.11, 0.36, np.linspace(-math.pi / 2, math.pi / 2, 181)) for c in CX]
ALPHA_BACK = [ell((c, -0.55), 0.11, 0.36, np.linspace(math.pi / 2, 3 * math.pi / 2, 181)) for c in CX]


def crossings(curve, c, ax, ay):
    s = [inside(p, c, ax, ay) for p in curve]
    return sum(1 for k in range(1, len(s)) if s[k] != s[k - 1])


for i, c in enumerate(CX):
    assert crossings(ALPHA_FRONT[i], (c, -0.02), 0.78, 0.42) == 1
    j = 1 - i
    for A in (ALPHA_FRONT[i], ALPHA_BACK[i], BETA[i]):
        for B in (ALPHA_FRONT[j], ALPHA_BACK[j], BETA[j]):
            assert np.min(np.linalg.norm(A[:, None, :] - B[None, :, :], axis=2)) > 0.3
    # the drawn a_i lies on the tube below the hole: inside the outer outline and below the lower lip of the hole
    for A in (ALPHA_FRONT[i], ALPHA_BACK[i]):
        assert all(inside(p, (c, 0.0), 1.35, 0.95) for p in A)
        assert all(p[1] < 0.06 - 0.5 * (0.2025 - (p[0] - c) ** 2) for p in A)

Q = np.zeros((4, 4), dtype=int)
for i in (0, 2):
    Q[i, i + 1], Q[i + 1, i] = 1, -1
assert (Q.T == -Q).all() and round(np.linalg.det(Q)) == 1

ALT = ("A surface with two holes, like a double ring. Round each hole runs a curve b i, and below each hole a small "
       "curve a i goes round the tube. The curve a one meets b one once, a two meets b two once, and the curves of "
       "different holes do not meet. On the right, the four by four matrix of the intersection form has the block "
       "with rows 0, 1 and minus 1, 0 twice on the diagonal and zeros elsewhere.")


@figure("g5-pdual-genus-two-form", size=(FULL * 0.9, 1.6), alt=ALT)
def plot(b):
    for pts in OUT:
        b.path(pts, color="ink", width=0.9)
    for c in CX:
        x = np.linspace(-0.45, 0.45, 61)
        b.path(np.stack([c + x, 0.06 - 0.5 * (0.2025 - x * x)], axis=1), color="ink", width=0.9)
        x = np.linspace(-0.32, 0.32, 41)
        b.path(np.stack([c + x, -0.02 + 0.6 * (0.1024 - x * x)], axis=1), color="ink", width=0.9)
    for i, c in enumerate(CX):
        b.path(BETA[i], color="series2", width=1.2)
        b.path(ALPHA_FRONT[i], color="series1", width=1.2)
        b.path(ALPHA_BACK[i], color="series1", width=0.8, dash="dashed")
        b.label((c - 0.78, 0.3), f"b_{i + 1}", pos="left", color="series2", size="footnotesize")
        b.label((c + 0.11, -0.75), f"a_{i + 1}", pos="right", color="series1", size="footnotesize")
    b.label((5.0, 0.0), r"Q_{M_2} = \begin{pmatrix} 0 & 1 & 0 & 0 \\ -1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ "
            r"0 & 0 & -1 & 0 \end{pmatrix}", pos="center", size="footnotesize", box=(3.2, 1.9))
    b.view(-2.75, 6.9, -1.05, 1.05)
