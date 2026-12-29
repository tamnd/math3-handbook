"""F11, Chapter 3, fig:eqvt-singleton. Paths from a fixed point a with free end points, pulled back to a.

Three paths p_1, p_2, p_3 go from a to the end points x_1, x_2, x_3 as cubic Bézier curves, and a loop l goes
from a around and back to a. On each path an arrow head points back toward a: it sits on the path and points from
a later sample to an earlier one. The program checks that each path starts at a and ends at its end point, that
the loop is closed at a, that the paths meet only at a, and that each arrow points toward the start of its path.
"""

import numpy as np

from mhb.figlib import figure

W, H = 4.4, 2.4
A = np.array([1.0, 1.2])
ENDS = [np.array(p) for p in ((3.6, 2.05), (3.9, 1.1), (3.3, 0.3))]
CTRL = [((1.8, 2.3), (2.8, 1.5)), ((2.0, 0.9), (3.0, 1.5)), ((1.6, 0.4), (2.6, 0.0))]


def bezier(p0, p1, p2, p3, n=60):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = (np.asarray(p, float) for p in (p0, p1, p2, p3))
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3


PATHS = [bezier(A, c1, c2, e) for (c1, c2), e in zip(CTRL, ENDS)]
LOOP = bezier(A, (-0.2, 2.4), (-0.4, 0.2), A, n=80)
for p, e in zip(PATHS, ENDS):
    assert np.allclose(p[0], A) and np.allclose(p[-1], e)
assert np.allclose(LOOP[0], A) and np.allclose(LOOP[-1], A)
for i in range(3):
    for j in range(i + 1, 3):
        d = np.min(np.linalg.norm(PATHS[i][5:, None, :] - PATHS[j][None, 5:, :], axis=2))
        assert d > 0.15, (i, j, d)
AT = 0.55
BACK = [(p[int(AT * (len(p) - 1)) + 1], p[int(AT * (len(p) - 1)) - 1]) for p in PATHS + [LOOP]]
for (q0, q1), p in zip(BACK, PATHS + [LOOP]):
    k = int(AT * (len(p) - 1))
    tangent = p[k + 1] - p[k - 1]
    assert np.dot(q1 - q0, tangent) < 0                  # the head points back along the path
ALT = ("A point a on the left. Three curved paths labelled p_1, p_2 and p_3 go from a to end points x_1, x_2 "
       "and x_3 on the right, and a loop labelled l leaves a and comes back to a on the left. On each path and on "
       "the loop an arrow head points back toward a.")


@figure("f11-eqvt-singleton", size=(W, H), alt=ALT)
def singleton(c):
    c.view(0, W, 0, H)
    for p in PATHS:
        c.curve(p, color="series1", width=1.0)
    c.curve(LOOP, color="series2", width=1.0)
    for q0, q1 in BACK:
        c.path([q0, q1], color="ink", width=0.8, arrow="->")
    for k, (p, e) in enumerate(zip(PATHS, ENDS)):
        c.point(e, f"x_{k + 1}", pos="right")
        c.label(p[len(p) // 3], f"p_{k + 1}", pos="above" if k < 2 else "below", color="series1",
                size="footnotesize")
    c.label(LOOP[len(LOOP) // 2], r"\ell", pos="left", color="series2", size="footnotesize")
    c.point(A, "a", pos="below", color="ink")
