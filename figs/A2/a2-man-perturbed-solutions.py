"""A2, Chapter 13, fig:man-perturbed-solutions. Perturbed systems spread along one direction when kappa is large.

For A = [[1, 0.2], [0.2, 1]] (kappa_2 = 1.5) and A = [[1, 0.9], [0.9, 1]] (kappa_2 = 19) and b = A(1, 1), the program
solves (A + E) y = b for 400 matrices E with random entries scaled to |E|_2 = 0.01. The solutions y are dots; the
exact x = (1, 1) is the cross. On the left they lie in a small round cloud; on the right in a thin cloud along
(1, -1), the singular vector of the smallest singular value, about eight times longer
(|A^-1|_2 is 10 against 1.25). The program checks that every
dot obeys the bound of Section 13.3, |y - x| / |x| <= kappa (e / (1 - kappa e)) with e = |E| / |A|.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(13)
X = np.array([1.0, 1.0])
EPS = 0.01


def cloud(a):
    b = a @ X
    pts = []
    for _ in range(400):
        e = RNG.standard_normal((2, 2))
        e *= EPS / np.linalg.norm(e, 2)
        pts.append(np.linalg.solve(a + e, b))
    return np.array(pts)


WELL = np.array([[1.0, 0.2], [0.2, 1.0]])
ILL = np.array([[1.0, 0.9], [0.9, 1.0]])
CLOUDS = []
for a, kappa in ((WELL, 1.5), (ILL, 19.0)):
    assert abs(np.linalg.cond(a, 2) - kappa) < 1e-9
    pts = cloud(a)
    rel = np.linalg.norm(pts - X, axis=1) / np.linalg.norm(X)
    e = EPS / np.linalg.norm(a, 2)
    assert rel.max() <= kappa * e / (1 - kappa * e)
    CLOUDS.append(pts)
SPREAD = [np.abs((p - X) @ np.array([1, -1]) / np.sqrt(2)).max() for p in CLOUDS]
assert 6 < SPREAD[1] / SPREAD[0] < 10

ALT = ("Two panels at the same scale, each with a black dot at the point x = (1, 1). Left: a small round cloud of dots "
       "around x. Right: a long thin cloud of dots through x along the direction (1, -1), many times "
       "longer than the cloud on the left.")


@figure("a2-man-perturbed-solutions", size=(FULL, 2.2), panels=2, alt=ALT)
def perturbed(a, b):
    for c, pts in zip((a, b), CLOUDS, strict=True):
        c.segment((0.83, 1), (1.17, 1), color="light", width=style.AXIS)
        c.segment((1, 0.83), (1, 1.17), color="light", width=style.AXIS)
        for p in pts:
            c.point(p, color="accent", r=0.7)
        c.point((1, 1), color="ink", r=2.0)
        c.label((1, 1), "x", pos="above right", size="footnotesize", gap=6)
    a.caption = r"$\kappa_2(A) = 1.5$"
    b.caption = r"$\kappa_2(A) = 19$"
