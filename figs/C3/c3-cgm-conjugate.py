"""C3, Chapter 12, fig:cgm-conjugate. The level curves of f(x) = x^T A x/2 with A = R diag(1, 8) R^T, R the rotation by
30 degrees, so that the minimizer is x* = 0, and the paths of steepest descent and of CG from x_0 = R (-3, 3/8). This
start is the worst one for steepest descent: each step multiplies the energy norm of the error by (8 - 1)/(8 + 1) =
7/9. The program checks that CG reaches x* in two steps to 1e-14, that its two directions are A-conjugate to 1e-13,
and that steepest descent multiplies the energy norm by 7/9 at each step and needs 28 steps to bring it below 1e-3
times the first."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

T = math.radians(30)
R = np.array([[math.cos(T), -math.sin(T)], [math.sin(T), math.cos(T)]])
A = R @ np.diag([1.0, 8.0]) @ R.T
X0 = R @ np.array([-3.0, 0.375])


def energy(x):
    return math.sqrt(x @ A @ x)


def descent(x, k):
    path = [x.copy()]
    for _ in range(k):
        r = -A @ x
        x = x + (r @ r) / (r @ A @ r) * r
        path.append(x.copy())
    return path


def cg(x, k):
    r = -A @ x
    p = r.copy()
    path, dirs = [x.copy()], []
    for _ in range(k):
        q = A @ p
        a = (r @ r) / (p @ q)
        x = x + a * p
        r1 = r - a * q
        dirs.append(p.copy())
        p = r1 + (r1 @ r1) / (r @ r) * p
        r = r1
        path.append(x.copy())
    return path, dirs


SD = descent(X0, 40)
CGP, DIRS = cg(X0, 2)
assert np.linalg.norm(CGP[2]) < 1e-14 and abs(DIRS[0] @ A @ DIRS[1]) < 1e-13
E0 = energy(X0)
assert all(abs(energy(SD[k + 1]) / energy(SD[k]) - 7 / 9) < 1e-12 for k in range(20))
assert next(k for k, x in enumerate(SD) if energy(x) < 1e-3 * E0) == 28

ALT = ("Nested ellipses, the level curves of a quadratic, tilted by 30 degrees and about three times as long as "
       "they are wide, with the minimizer at the centre. From a start at the lower left, a grey zigzag path of "
       "steepest descent bounces across the valley toward the centre. The path of CG, in colour, takes two "
       "straight steps and ends at the centre.")


@figure("c3-cgm-conjugate", size=(WIDE, 2.4), aspect="equal", alt=ALT)
def conjugate(c):
    c.view(-3.6, 3.6, -2.2, 2.2)
    ts = np.linspace(0, 2 * math.pi, 181)
    for lev in (0.25, 1, 2.25, 4, 6.25, 9, 12.25):
        pts = [tuple(math.sqrt(lev) * (R @ np.array([math.cos(t), math.sin(t) / math.sqrt(8)]))) for t in ts]
        c.polyline(pts, color="light", width=0.6)
    c.polyline([tuple(x) for x in SD[:12]], color="muted", width=0.7)
    c.polyline([tuple(x) for x in CGP], color="accent", width=1.2)
    for x in CGP:
        c.point(tuple(x), r=1.4, color="accent")
    c.label(tuple(X0), "x_0", pos="left", size="footnotesize")
    c.label((0, 0), "x_*", pos="below right", size="footnotesize")
