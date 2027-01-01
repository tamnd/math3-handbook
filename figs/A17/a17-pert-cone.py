"""A17, Chapter 6, fig:pert-cone. The eigenvalues of A(s, t) = [[s, t], [t, -s]] form a double cone.

The method: the point (s, t, lam) lies on the surface exactly when lam is an eigenvalue of A(s, t). The program
builds the two sheets lam = +r and lam = -r, r = (s^2 + t^2)^(1/2), over the disc r <= 1 from flat quadrilaterals,
and it checks with numpy.linalg.eigvalsh at every corner that the corner height is an eigenvalue of A(s, t). On the
cone it draws two slices. The slice s = EPS (blue) is the pair of curves lam = +-(t^2 + EPS^2)^(1/2): the two
eigenvalues of the line t -> A(EPS, t) stay apart by at least 2 EPS. The slice s = 0 (orange) is the pair of lines
lam = t and lam = -t, which cross at the origin. The program checks these eigenvalues with eigvalsh too.
"""

import numpy as np

from mhb.figlib import FULL, figure

EPS = 0.35
R = 1.0


def eig(s, t):
    return np.linalg.eigvalsh(np.array([[s, t], [t, -s]]))


NA, NR = 36, 5
ang = np.linspace(0, 2 * np.pi, NA + 1)
rad = np.linspace(0, R, NR + 1)


def corner(r, a, sign):
    s, t = r * np.cos(a), r * np.sin(a)
    return (s, t, sign * r)


for r in rad:
    for a in ang:
        s, t = r * np.cos(a), r * np.sin(a)
        assert np.allclose(eig(s, t), [-r, r], atol=1e-12)

tt = np.linspace(-np.sqrt(R ** 2 - EPS ** 2), np.sqrt(R ** 2 - EPS ** 2), 41)
HYP = [np.sqrt(t * t + EPS ** 2) for t in tt]
for t, h in zip(tt, HYP):
    assert np.allclose(eig(EPS, t), [-h, h], atol=1e-12)
    assert h >= EPS - 1e-15
ts = np.linspace(-R, R, 21)
for t in ts:
    assert np.allclose(eig(0.0, t), sorted([t, -t]), atol=1e-12)
GAP = 2 * min(HYP)
assert abs(GAP - 2 * EPS) < 1e-12


def lift(s, t, lam, sign, d=0.02):
    """Move a point of a sheet by d away from the axis of the cone, so that the facets do not cover the curve."""
    r = np.hypot(s, t)
    return (s + d * s / r, t + d * t / r, lam - sign * d)


ALT = ("A double cone in space with its tip at the origin: the upper sheet is the larger eigenvalue and the lower "
       "sheet the smaller one of the matrix with rows (s, t) and (t, minus s). In the vertical plane s = 0 two "
       "orange lines cross at the tip. In the parallel plane s = 0.35 two blue curves, one on each sheet, bend away "
       "from each other and never meet.")


@figure("a17-pert-cone", size=(FULL, 3.0), view=(-60, 18), alt=ALT)
def cone(cv):
    for sign in (1, -1):
        for i in range(NR):
            for j in range(NA):
                quad = [corner(rad[i], ang[j], sign), corner(rad[i + 1], ang[j], sign),
                        corner(rad[i + 1], ang[j + 1], sign), corner(rad[i], ang[j + 1], sign)]
                cv.polygon3(quad, fill="muted", k=0.86, opacity=0.8, edge=None)
        rim = [corner(R, a, sign) for a in ang]
        for p, q in zip(rim[:-1], rim[1:]):
            cv.segment3(p, q, color="muted", width=0.5)
    for sign in (1, -1):
        pts = [lift(EPS, t, sign * h, sign) for t, h in zip(tt, HYP)]
        for p, q in zip(pts[:-1], pts[1:]):
            cv.segment3(p, q, color="series1", width=1.3)
    cv.segment3((0, -R, -R), (0, R, R), color="series2", width=1.3)
    cv.segment3((0, -R, R), (0, R, -R), color="series2", width=1.3)
    cv.arrow3((0, 0, 0), (0, 0, 1.45), color="ink", width=0.5, label=r"\lambda", pos="above")
    cv.arrow3((0, 0, 0), (1.5, 0, 0), color="ink", width=0.5, label=r"s", pos="below")
    cv.arrow3((0, 0, 0), (0, 1.5, 0), color="ink", width=0.5, label=r"t", pos="right")
    cv.label((EPS, tt[-1], HYP[-1]), r"s = 0.35", pos="above right", color="series1", size="footnotesize")
    cv.label((0, -R, R), r"s = 0", pos="below left", color="series2", size="footnotesize")
