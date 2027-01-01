"""A17, Chapter 7, fig:psdm-cone. The positive semidefinite 2 x 2 real symmetric matrices form a round cone.

The real symmetric matrix [[u + v, w], [w, u - v]] is the point (v, w, u). Its eigenvalues are u + r and u - r with
r = (v^2 + w^2)^(1/2), so it is positive semidefinite exactly when u >= r. The method: the program builds the cone
u = r over the disc r <= RMAX from flat quadrilaterals, checks with numpy.linalg.eigvalsh at every corner that the
smaller eigenvalue is 0, and checks the two points of the opening of the chapter: B - A = diag(1, 0) is (1/2, 0, 1/2),
on the cone, and B^2 - A^2 = [[3, 1], [1, 0]] is (3/2, 1, 3/2), outside the cone, since its r is sqrt(13)/2 > 3/2.
"""

import numpy as np

from mhb.figlib import FULL, figure

RMAX = 2.0


def mat(v, w, u):
    return np.array([[u + v, w], [w, u - v]])


def coords(M):
    return ((M[0, 0] - M[1, 1]) / 2, M[0, 1], (M[0, 0] + M[1, 1]) / 2)


NA, NR = 72, 4
ang = np.linspace(0, 2 * np.pi, NA + 1)
rad = np.linspace(0, RMAX, NR + 1)


def corner(r, a):
    return (r * np.cos(a), r * np.sin(a), r)


for r in rad:
    for a in ang:
        v, w, u = corner(r, a)
        lo, hi = np.linalg.eigvalsh(mat(v, w, u))
        assert abs(lo) < 1e-12 and np.isclose(hi, 2 * r)

A = np.array([[1.0, 1.0], [1.0, 1.0]])
B = np.array([[2.0, 1.0], [1.0, 1.0]])
P1 = coords(B - A)
P2 = coords(B @ B - A @ A)
assert np.allclose(P1, (0.5, 0, 0.5)) and np.allclose(P2, (1.5, 1, 1.5))
assert np.isclose(np.hypot(P1[0], P1[1]), P1[2])
assert np.isclose(np.hypot(P2[0], P2[1]), np.sqrt(13) / 2) and np.sqrt(13) / 2 > P2[2]
assert np.min(np.linalg.eigvalsh(mat(*P2))) < 0
LEVEL = [(1.5 * np.cos(a), 1.5 * np.sin(a), 1.5) for a in ang[::2]]

ALT = ("A round cone in space with its tip at the origin, opening upward along the axis u; the other axes are v and "
       "w. A dashed circle goes around the cone at the height 3/2. One colored point lies on the surface of the cone "
       "near the tip, labeled B minus A. A second colored point at the height 3/2 lies outside the dashed circle, "
       "labeled B squared minus A squared.")


@figure("a17-psdm-cone", size=(FULL, 3.0), view=(-60, 18), alt=ALT)
def cone(cv):
    for i in range(NR):
        for j in range(NA):
            quad = [corner(rad[i], ang[j]), corner(rad[i + 1], ang[j]), corner(rad[i + 1], ang[j + 1]),
                    corner(rad[i], ang[j + 1])]
            cv.polygon3(quad, fill="muted", k=0.86, opacity=0.75, edge=None)
    rim = [corner(RMAX, a) for a in ang]
    for p, q in zip(rim[:-1], rim[1:]):
        cv.segment3(p, q, color="muted", width=0.5)
    for p, q in zip(LEVEL[:-1], LEVEL[1:]):
        cv.segment3(p, q, color="ink", width=0.5, dash="dashed")
    cv.arrow3((0, 0, 0), (0, 0, 2.95), color="ink", width=0.5, label=r"u", pos="above")
    cv.arrow3((0, 0, 0), (2.6, 0, 0), color="ink", width=0.5, label=r"v", pos="below")
    cv.arrow3((0, 0, 0), (0, 2.6, 0), color="ink", width=0.5, label=r"w", pos="right")
    cv.segment3((0, 0, 1.5), P2, color="accent", width=0.6, dash="dashed")
    cv.point(P1, r"B - A", pos="above", color="accent", size="footnotesize")
    cv.point(P2, r"B^2 - A^2", pos="right", color="accent", size="footnotesize")
