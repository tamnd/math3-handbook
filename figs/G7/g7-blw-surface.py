"""G7, Chapter 9, fig:blw-surface. The real blow-up of the plane at a point, drawn as a winding surface.

The line through the origin with the angle t is drawn at the height that grows with t. The program checks that each point
(r cos t, r sin t) and the direction [cos t : sin t] satisfy the equation xv = yu of the blow-up, and that the directions
at t = 0 and t = pi are the same.
"""

import numpy as np

from mhb.figlib import figure, style, tint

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
    ring = [(np.cos(a), np.sin(a), FLOOR) for a in np.linspace(0, 2 * np.pi, 73)]
    cv.path(ring, color="muted", width=style.AXIS, closed=True)
    for t in ANG[:-1:2]:
        d = np.array([np.cos(t), np.sin(t), 0])
        cv.path([[0, 0, FLOOR] - d, [0, 0, FLOOR] + d], color="muted" if t else "ink", width=0.4 if t else 0.9)
    cv.point((0, 0, FLOOR), color="ink", r=2.2)
    # The steps, from the back to the front. Each step is filled, and then its lines are drawn.
    steps = [(k, s) for k in range(N) for s in (1, -1)]
    mid = lambda ks: pt(0.6 * ks[1], (ANG[ks[0]] + ANG[ks[0] + 1]) / 2) @ cv.camera.eye
    for k, s in sorted(steps, key=mid):
        t0, t1 = ANG[k], ANG[k + 1]
        cv.path([pt(0, t0), pt(s, t0), pt(s, t1), pt(0, t1)], color=None, fill=tint("series1", 0.75), opacity=0.85, closed=True)
        for j in (k, k + 1):
            if j % 2 == 0:
                end = j in (0, N)
                cv.path([pt(0, ANG[j]), pt(s, ANG[j])], color="ink" if end else "series1", width=1.1 if end else 0.5)
        cv.path([pt(s, t0), pt(s, t1)], color="series1", width=0.8)
    cv.path([pt(0, 0), pt(0, np.pi)], color="series2", width=2.0)
    cv.label((0, 0, H), "E", pos="above", color="series2", gap=5)
    cv.label((0, 0, FLOOR), "p", pos="below", gap=5, halo=True)
