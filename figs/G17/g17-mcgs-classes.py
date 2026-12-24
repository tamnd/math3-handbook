r"""G17, Chapter 10, fig:mcgs-classes.

The unit square and its image under three matrices in the basis a, b. The column (u, v) is the point of the page with the height u
and with v to the right.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

TA, TB = np.array([[1, 1], [0, 1]]), np.array([[1, 0], [-1, 1]])
MATRICES = [TA @ TB, TA, TA @ np.array([[1, 0], [1, 1]])]
assert [int(np.trace(m)) for m in MATRICES] == [1, 2, 3]
assert (np.linalg.matrix_power(MATRICES[0], 6) == np.eye(2)).all() and (TB @ np.array([[1, 0], [1, 1]]) == np.eye(2)).all()
VALUES, VECTORS = np.linalg.eigh(MATRICES[2])           # the matrix is symmetric
assert abs(VALUES[1] - 2.618) < 1e-3 and abs(VECTORS[:, 0] @ VECTORS[:, 1]) < 1e-12

NAMES = ["$T_aT_b$", "$T_a$", "$T_aT_b^{-1}$"]
LABELS = [(("-b", "below"), ("a + b", "above")), (("a", "above"), ("a + b", "above")),
          (("2a + b", "right"), ("a + b", "right"))]

ALT = ("Three pictures with a light grid, the unit square in grey, and its image, a shaded parallelogram with the images of a and b as arrows. "
       "Left: a goes to minus b, and b goes to a plus b. Middle: a stays, and b goes to a plus b. Right: a goes to 2a plus b, and b to a "
       "plus b; a dashed line follows the long direction, and another one is at right angles to it.")


def page(x):
    return (float(x[1]), float(x[0]))


@figure("g17-mcgs-classes", size=(FULL, 2.35), panels=3, share=True, alt=ALT)
def classes(*panels):
    e, f = np.array([1, 0]), np.array([0, 1])
    for k, (c, m) in enumerate(zip(panels, MATRICES)):
        c.view(-1.35, 2.35, -0.95, 3.25)
        c.grid(-1, 2, 0, 3)
        c.path([page(x) for x in (0 * e, e, e + f, f)], color="muted", width=0.9, closed=True)
        image = [page(m @ x) for x in (0 * e, e, e + f, f)]
        area = sum(image[i - 1][0] * image[i][1] - image[i][0] * image[i - 1][1] for i in range(4)) / 2
        assert abs(abs(area) - 1) < 1e-12
        c.region(image, k=0.72)
        c.path(image, color="accent", width=0.8, closed=True)
        c.arrow((0, 0), page(m @ e), color="accent", width=1.4)
        c.arrow((0, 0), page(m @ f), color="ink", width=1.4)
        c.caption = NAMES[k]
        (p, v), (q, w) = LABELS[k]
        c.label(page(m @ e), p, pos=v, color="accent", size="footnotesize")
        c.label(page(m @ f), q, pos=w, size="footnotesize")
        if k == 2:
            for j, (s, t) in ((1, (-0.9, 3.55)), (0, (-1.4, 1.4))):
                d = VECTORS[:, j] * (1 if VECTORS[0, j] > 0 else -1)
                c.path([page(s * d), page(t * d)], color="ink", width=0.7, dash="dashed")
