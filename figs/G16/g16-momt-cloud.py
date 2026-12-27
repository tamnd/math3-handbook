"""G16, Chapter 5, fig:momt-cloud. The diagonals of 2000 matrices U diag(3, 1, 0) U*, U a random unitary matrix.

The plane a_11 + a_22 + a_33 = 4 has the orthonormal coordinates (a_11 - a_22)/sqrt 2 and (a_11 + a_22 - 2 a_33)/sqrt 6.
The program asserts the plane, that the diagonal is the mean of the eigenvalues with the weights |u_jk|^2, and that each
point lies in the hexagon with the corners at the permutations of (3, 1, 0).
"""

import itertools
import math

import numpy as np

from mhb.figlib import figure, style

SPEC = np.array([3.0, 1.0, 0.0])
rng = np.random.default_rng(16)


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


def flat(d):
    d = np.asarray(d, float)
    return np.stack([(d[..., 0] - d[..., 1]) / math.sqrt(2), (d[..., 0] + d[..., 1] - 2 * d[..., 2]) / math.sqrt(6)],
                    axis=-1)


CLOUD = []
for _ in range(2000):
    u = unitary()
    d = (np.abs(u) ** 2) @ SPEC
    assert np.allclose(d, np.diag(u @ np.diag(SPEC) @ u.conj().T).real)
    assert math.isclose(d.sum(), 4) and d.min() > 0 and d.max() < 3
    CLOUD.append(d)
CORNERS = sorted(set(itertools.permutations((3, 1, 0))), key=lambda p: math.atan2(*flat(p)[::-1]))
assert len(CORNERS) == 6

ALT = ("A cloud of small blue dots fills a hexagon with six black corner dots. The corners are labeled with "
       "the six orders of the numbers 3, 1 and 0. Few dots lie near the corners.")


@figure("g16-momt-cloud", size=(3.7, 3.1), alt=ALT)
def draw(c):
    c.path(flat(CORNERS), color="ink", width=style.VECTOR, closed=True)
    c.scatter(flat(CLOUD), color="series1", r=0.55)
    for p in CORNERS:
        x, y = flat(p)
        pos = ("above" if y > 0 else "below") if abs(y) > 1.3 else ""
        pos += (" right" if x > 0 else " left") if abs(x) > 0.1 else ""
        c.point((x, y), color="ink", r=2.0)
        c.label((x, y), "(%d, %d, %d)" % p, pos=pos.strip(), size="footnotesize")
