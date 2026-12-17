"""N4, Chapter 9, fig:lzn-adapted-norm. A norm adapted to a sink.

A = [[-1, 4], [0, -1]] has the double eigenvalue -1, yet |y(t)| for a solution of y' = A y can grow for a while:
d/dt |y|^2 = 2 <A y, y> = 2(-y1^2 + 4 y1 y2 - y2^2), which is positive near the diagonal. Left: circles about the
origin, with the arcs where the field points outward in accent, and the two orbits from (0, 0.4) and (0, -0.4),
which leave the circle of radius 0.4. Right: the ellipses y1^2 + 16 y2^2 = c^2 of the adapted norm of
lem:lzn-adapted (D = diag(1, 1/4)), which every orbit crosses inward: d/dt (y1^2 + 16 y2^2) = -2 y1^2 + 8 y1 y2 -
32 y2^2 < 0.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, linear_orbit, pieces

from mhb.figlib import FULL, figure, style

A = np.array([[-1.0, 4.0], [0.0, -1.0]])
BOX = (-1.0, 1.0, -0.5, 0.5)
P = np.diag([1.0, 16.0])
M = A.T @ P + P @ A
assert np.all(np.linalg.eigvalsh(M) < 0)
assert np.allclose(M, [[-2, 4], [4, -32]])
ORB = [linear_orbit(A, (0.0, s * 0.4), 0.0, 12.0, 1200) for s in (1, -1)]
peak = max(math.hypot(*p) for p in ORB[0])
assert abs(peak - max(math.hypot(4 * 0.4 * t * math.exp(-t), 0.4 * math.exp(-t))
                      for t in np.linspace(0, 12, 12001))) < 1e-3
assert peak > 0.6
adapted = [math.sqrt(p @ P @ p) for p in ORB[0]]
assert all(b < a for a, b in zip(adapted, adapted[1:]))
RADII = [0.15, 0.3, 0.45]
LEVELS = [0.3, 0.6, 0.9, 1.2, 1.6]


def ring(rx, ry, n=721):
    return [(rx * math.cos(s), ry * math.sin(s)) for s in np.linspace(0, 2 * math.pi, n)]


ALT = ("Two panels of the same window. Left: three circles about the origin, each with two short accent arcs near "
       "the diagonal; two curves start at (0, 0.4) and (0, -0.4), swing out beyond the circles and come back to the "
       "origin. Right: the same two curves among flat ellipses about the origin; each ellipse is crossed only "
       "inward.")
H_IN = 1.6


@figure("n4-lzn-adapted-norm", size=(FULL, H_IN), panels=2, share=False, alt=ALT)
def adapted_norm(a, b):
    frame(a, *BOX)
    for r in RADII:
        pts = ring(r, r)
        a.path(pts, color="muted", width=style.GRID)
        hot = [(x, y) if -x * x + 4 * x * y - y * y > 0 else (9.0, 9.0) for x, y in pts]
        for q in pieces(hot, BOX):
            a.path(q, color="accent", width=style.CTRL)
    for o in ORB:
        draw_orbit(a, o, BOX, at=0.2, width=style.CTRL)
    a.point((0.0, 0.0), r=2.0)
    a.caption = r"circles $|\mathbf{y}| = r$"
    frame(b, *BOX)
    for c in LEVELS:
        for q in pieces(ring(c, c / 4), BOX):
            b.path(q, color="muted", width=style.GRID)
    for o in ORB:
        draw_orbit(b, o, BOX, at=0.2, width=style.CTRL)
    b.point((0.0, 0.0), r=2.0)
    b.caption = r"ellipses $y_1^2 + 16y_2^2 = c^2$"
