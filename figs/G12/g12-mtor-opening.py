"""G12, Chapter 8, fig:mtor-opening.

The cyclic shift Q of the coordinates of R^5. The unit vectors e_0, ..., e_4 are projected to the two planes that Q
keeps.

The program checks that Q keeps the planes of c_k and s_k, that it turns them by 72 k degrees, that the planes are
perpendicular, and that the projection of e_j has the length sqrt(2/5).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Q = np.roll(np.eye(5), 1, axis=0)
for i in range(5):
    assert np.allclose(Q @ np.eye(5)[i], np.eye(5)[(i + 1) % 5])


def plane(k):
    a = 2 * math.pi * k * np.arange(5) / 5
    return np.sqrt(2 / 5) * np.stack([np.cos(a), np.sin(a)], axis=1)


B = {k: plane(k) for k in (1, 2)}
assert np.allclose(np.hstack([B[1], B[2]]).T @ np.hstack([B[1], B[2]]), np.eye(4)) and np.isclose(np.linalg.det(Q), 1)
for k, b in B.items():
    t = 2 * math.pi * k / 5
    assert np.allclose(b.T @ Q @ b, [[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    assert np.allclose(np.linalg.norm(b, axis=1), math.sqrt(2 / 5))
ALT = ("Two sets of five points on a circle with arrows from each point to the next. On the left the arrows form a "
       "pentagon, on the right a star with five tips.")


@figure("g12-mtor-opening", size=(FULL, 2.75), panels=2, alt=ALT)
def picture(l, r):
    for k, c in ((1, l), (2, r)):
        b = B[k]
        c.circle((0, 0), math.sqrt(2 / 5), color="light", width=0.6)
        for j in (0, 1):
            c.path([(0, 0), b[j]], color="muted", width=0.5)
        c.angle((0, 0), b[0], b[1], label=rf"{72 * k}^\circ", r=9)
        for j in range(5):
            p, q = b[j], b[(j + 1) % 5]
            d = (q - p) / np.linalg.norm(q - p)
            c.path([p + 0.03 * d, q - 0.03 * d], color="accent", width=1.1, arrow="->")
            c.point(p, r=1.8)
            c.label(p, rf"\mathbf{{e}}_{j}", pos=72.0 * k * j, gap=4)
    l.caption, r.caption = r"a turn by $72^\circ$", r"a turn by $144^\circ$"
