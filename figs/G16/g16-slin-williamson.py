"""G16, Chapter 1, fig:slin-williamson. Sections of the ellipsoid Q < 1 for Q = 2q1^2 + 2q1q2 + 2q2^2 + p1^2 + p2^2.

The program finds r_1^2 = 1/sqrt 3 and r_2^2 = 1 from the eigenvalues of J_0 S, builds the symplectic map to the normal
form, and asserts that it is symplectic and turns Q into |z_1|^2/r_1^2 + |z_2|^2/r_2^2 to 1e-12.
"""

import math

import numpy as np

from mhb.figlib import figure

O = np.zeros((2, 2))
J0 = np.block([[O, -np.eye(2)], [np.eye(2), O]])
K = np.array([[2.0, 1.0], [1.0, 2.0]])
S = np.block([[K, O], [O, np.eye(2)]])   # the order is q1, q2, p1, p2
R2 = np.sort(1 / np.linalg.eigvals(J0 @ S).imag[np.linalg.eigvals(J0 @ S).imag > 0])
assert np.max(abs(R2 - np.array([1 / math.sqrt(3), 1]))) < 1e-12
h = math.sqrt(0.5)
U = np.array([[h, h], [h, -h]])          # the columns are eigenvectors of K for 3 and 1
a = np.diag([3 ** -0.25, 1.0])
P = np.block([[U @ a, O], [O, U @ np.linalg.inv(a)]])
assert np.max(abs(P.T @ J0 @ P - J0)) < 1e-12
assert np.max(abs(P.T @ S @ P - np.diag([1 / R2[0], 1 / R2[1]] * 2))) < 1e-12

T = np.linspace(0, 2 * math.pi, 181)


def section(i, j, M):
    """The outline of the section of <Mz, z> < 1 by the plane of the coordinates i and j, and its area."""
    m = M[np.ix_((i, j), (i, j))]
    w, v = np.linalg.eigh(m)
    return (v @ np.diag(w ** -0.5) @ np.array([np.cos(T), np.sin(T)])).T, math.pi / math.sqrt(np.linalg.det(m))


N = P.T @ S @ P
PANELS = ((section(0, 1, S), "q_1", "q_2", "accent"), (section(0, 2, S), "q_1", "p_1", "accent"),
          (section(0, 2, N), "q_1'", "p_1'", "accent"), (section(1, 3, N), "q_2'", "p_2'", "accent"))
for (_, area), want in zip(PANELS[1][:1] + PANELS[2][:1] + PANELS[3][:1], (2.221, 1.814, 3.142)):
    assert abs(area - want) < 5e-4

ALT = ("Four panels. The first has a tilted ellipse in the plane of q1 and q2, the second an upright ellipse in the "
       "plane of q1 and p1. The third and the fourth have discs, the second disc larger than the first.")


@figure("g16-slin-williamson", size=(5.3, 1.75), panels=4, alt=ALT)
def williamson(*cs):
    for c, ((pts, area), x, y, col) in zip(cs, PANELS):
        c.view(-1.3, 1.95, -1.25, 1.65)
        c.region(pts, color=col, k=0.8, edge=col, width=1.2)
        c.axes(-1.2, 1.55, -1.2, 1.2, xlabel=x, ylabel=y, xticks=(-1, 1), yticks=(-1, 1), over=0.15, zero="",
               xticklabels=("", ""), yticklabels=("", ""))
        c.caption = f"area {area:.3f}"
