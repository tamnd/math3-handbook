"""A17, Chapter 6, fig:pert-discs. The discs of Bauer and Fike for a matrix whose eigenvector matrix has the condition
number 100, and the eigenvalues of 400 random changes of the matrix.

A = [[1, 9.9], [0, 2]] has the eigenvectors (1, 0) and (9.9, 1), and X = [[1, 9.9], [0, 1]] has the singular values
10 and 0.1, so kappa(X) = 100. The method: the program checks
A X = X diag(1, 2) and kappa(X) = 100, draws 400 complex matrices E with Gaussian entries (a fixed seed) scaled to the
operator norm eps = 0.003, computes the eigenvalues of A + E, checks that each lies in a disc of radius 100 eps around
1 or 2, and checks the largest distance from the nearer center against the number in the caption. The eigenvalue
condition number |y||x|/|y* x| of both eigenvalues is 9.95, which gives the small dashed circles.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[1.0, 9.9], [0.0, 2.0]])
X = np.array([[1.0, 9.9], [0.0, 1.0]])
assert np.allclose(A @ X, X @ np.diag([1.0, 2.0]))
s = np.linalg.svd(X, compute_uv=False)
assert np.allclose(s, [10.0, 0.1], rtol=1e-12)
COND = np.hypot(9.9, 1.0)
assert np.isclose(COND, 9.95, atol=1e-3)
eps = 0.003
rng = np.random.default_rng(6)
PTS, DIST = [], []
for _ in range(400):
    E = rng.standard_normal((2, 2)) + 1j * rng.standard_normal((2, 2))
    E *= eps / np.linalg.norm(E, 2)
    for z in np.linalg.eigvals(A + E):
        d = min(abs(z - 1), abs(z - 2))
        assert d <= 100 * eps + 1e-12
        PTS.append((z.real, z.imag))
        DIST.append(d)
MAXD = max(DIST)
assert abs(MAXD - 0.0303) < 5e-5  # the number in the caption
if __name__ == "__main__":
    print(f"largest distance {MAXD:.5f}")

ALT = ("Two panels. Left: two large circles of radius 0.3 around the points 1 and 2 of the real axis, and around "
       "each center a small cloud of colored dots. Right: the cloud near 1, enlarged; the dots lie close to a dashed "
       "circle of radius 0.03, a few of them a little outside it.")


@figure("a17-pert-discs", size=(FULL, 2.3), panels=2, share=False, ratios=(2.2, 1), alt=ALT)
def discs(a, b):
    a.view(0.55, 2.45, -0.42, 0.42)
    a.line((0.55, 0), (2.45, 0))
    for c in (1.0, 2.0):
        a.circle((c, 0), 100 * eps, color="ink")
    a.scatter(PTS, color="series1", r=0.6)
    for c in (1.0, 2.0):
        a.point((c, 0), label=f"{c:.0f}", pos="below", r=1.2, gap=10)
    a.label((1.0 + 0.3 * np.cos(0.8), 0.3 * np.sin(0.8)), r"r = 0.3", pos="above right", size="footnotesize")
    a.caption = r"the discs of radius $\kappa(X)\varepsilon = 0.3$"
    w = 0.045
    b.view(1 - w, 1 + w, -w, w)
    b.line((1 - w, 0), (1 + w, 0))
    b.circle((1.0, 0), COND * eps, color="ink", dash="dashed")
    b.scatter([p for p in PTS if abs(p[0] - 1) < w], color="series1", r=0.8)
    b.point((1.0, 0), r=1.2)
    b.label((1 + COND * eps * np.cos(0.8), COND * eps * np.sin(0.8)), r"r = 0.03", pos="above right",
            size="footnotesize", halo=True)
    b.caption = r"near $1$, enlarged"
