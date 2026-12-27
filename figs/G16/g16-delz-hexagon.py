"""G16, Chapter 7, fig:delz-hexagon. The points (a_11, a_22) for 3000 matrices U diag(3, 1, 0) U*, U random unitary.

The program asserts that the diagonal is the mean of the eigenvalues with the weights |u_jk|^2, that each point lies
in the hexagon with the corners at the first two entries of the permutations of (3, 1, 0), and that this hexagon has
the area 6.5.
"""

import itertools
import math

import numpy as np

from mhb.figlib import figure, style

SPEC = np.array([3.0, 1.0, 0.0])
rng = np.random.default_rng(7)


def unitary():
    """Gram and Schmidt on the rows of a Gaussian matrix."""
    u = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    for i in range(3):
        for _ in range(2):
            for k in range(i):
                u[i] -= (u[k].conj() @ u[i]) * u[k]
        u[i] /= np.linalg.norm(u[i])
    assert np.allclose(u @ u.conj().T, np.eye(3))
    return u


CORNERS = sorted({p[:2] for p in itertools.permutations((3, 1, 0))},
                 key=lambda p: math.atan2(p[1] - 4 / 3, p[0] - 4 / 3))
assert len(CORNERS) == 6
NEXT = CORNERS[1:] + CORNERS[:1]
assert math.isclose(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(CORNERS, NEXT)) / 2, 6.5)

CLOUD = []
for _ in range(3000):
    u = unitary()
    d = (np.abs(u) ** 2) @ SPEC
    assert np.allclose(d, np.diag(u @ np.diag(SPEC) @ u.conj().T).real)
    for p, q in zip(CORNERS, NEXT):
        assert (q[0] - p[0]) * (d[1] - p[1]) - (q[1] - p[1]) * (d[0] - p[0]) > 0
    CLOUD.append(d[:2])

ALT = ("Two axes and a hexagon that is filled with small blue dots. The hexagon has six black corner dots with the "
       "labels (1, 0), (3, 0), (3, 1), (1, 3), (0, 3) and (0, 1). Few dots lie near the corners.")


@figure("g16-delz-hexagon", size=(3.7, 3.3), alt=ALT)
def draw(c):
    c.path([(0, 0), (3.6, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, 0), (0, 3.6)], color="ink", width=style.AXIS, arrow="->")
    c.label((3.6, 0), "a_{11}", pos="right", size="footnotesize")
    c.label((0, 3.6), "a_{22}", pos="above", size="footnotesize")
    c.path(CORNERS, color="ink", width=style.VECTOR, closed=True)
    c.scatter(CLOUD, color="series1", r=0.5)
    where = {(1, 0): "below", (3, 0): "below", (3, 1): "right", (1, 3): "above right", (0, 3): "left", (0, 1): "left"}
    for p in CORNERS:
        c.point(p, color="ink", r=2.0)
        c.label(p, "(%d, %d)" % p, pos=where[p], size="footnotesize")
