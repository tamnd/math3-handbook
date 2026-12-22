"""G7, Chapter 9, fig:blw-surface. The real blow-up of the plane at a point, drawn as a winding surface.

The line through the origin with the angle t is drawn at the height that grows with t. The program checks that each point
(r cos t, r sin t) and the direction [cos t : sin t] satisfy the equation xv = yu of the blow-up, and that the directions
at t = 0 and t = pi are the same.
"""

import numpy as np

from mhb.figlib import figure, style

N, H, FLOOR = 24, 1.9, -0.85
ANG = np.linspace(0, np.pi, N + 1)
for t in ANG:
    for r in (-1.0, 0.0, 0.4, 1.0):
        x, y, u, v = r * np.cos(t), r * np.sin(t), np.cos(t), np.sin(t)
        assert abs(x * v - y * u) < 1e-12
assert np.allclose(np.cos(ANG[0]) * np.sin(ANG[-1]), np.sin(ANG[0]) * np.cos(ANG[-1]))


def pt(r, t):
    return np.array([r * np.cos(t), r * np.sin(t), H * t / np.pi])


ALT = ("A surface like a winding staircase over a round disc. Each step is a line through a vertical axis, and the lines turn "
       "by half a turn from the bottom to the top. The axis is thick. The same lines are drawn in the disc, where all of "
       "them pass through one marked point.")


@figure("g7-blw-surface", size=(3.3, 3.3), view=(-62, 24), alt=ALT)
def surface(cv):
    for t0, t1 in zip(ANG, ANG[1:]):
        for s in (1, -1):
            cv.polygon3([pt(0, t0), pt(s, t0), pt(s, t1), pt(0, t1)], fill="series1", k=0.72, opacity=0.8, edge=None)
            cv.segment3(pt(s, t0), pt(s, t1), color="series1", width=0.8)
    for k, t in enumerate(ANG):
        end = k in (0, N)
        if k % 2 == 0:
            for s in (1, -1):
                cv.segment3(pt(0, t), pt(s, t), color="ink" if end else "series1", width=1.1 if end else 0.5)
    for t0, t1 in zip(ANG, ANG[1:]):
        cv.segment3(pt(0, t0), pt(0, t1), color="series2", width=2.0)
    ring = [np.array([np.cos(a), np.sin(a), FLOOR]) for a in np.linspace(0, 2 * np.pi, 73)]
    for p, q in zip(ring, ring[1:]):
        cv.segment3(p, q, color="muted", width=style.AXIS)
    for t in ANG[:-1:2]:
        d = np.array([np.cos(t), np.sin(t), 0])
        cv.segment3([0, 0, FLOOR] - d, [0, 0, FLOOR] + d, color="muted" if t else "ink", width=0.4 if t else 0.9)
    cv.point((0, 0, FLOOR), color="ink", r=2.2)
    cv.label((0, 0, H), "E", pos="above", color="series2", gap=5)
    cv.label((0, 0, FLOOR - 0.45), "p", pos="center")
