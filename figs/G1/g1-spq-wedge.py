"""G1, Chapter 3, fig:spq-wedge. The wedge of two circles and the cone on a circle.

(a) Two circles of radius 1 with centres (-1, 0) and (1, 0) meet only at the origin; the program checks that the
distance between their centres is the sum of the radii, so the union in the plane is a copy of S^1 v S^1 with the base
points glued at 0. (b) The cone C S^1 = (S^1 x [0, 1]) / (S^1 x {1}): the map (p, t) -> ((1 - t) p, 1.4 t) sends the
circle S^1 x {t} to a circle of radius 1 - t at the height 1.4 t, and the whole top circle to the apex. The program
checks that the map is injective below the top; the drawing scales the cone by 1.5. Some segments from the base to the apex are drawn.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C1, C2 = (-1.0, 0.0), (1.0, 0.0)
assert math.dist(C1, C2) == 2.0
H = 1.4
K = 1.5                                   # the drawn size of the cone


def cone(th, t):
    return K * np.array([(1 - t) * math.cos(th), (1 - t) * math.sin(th), H * t])


pts = [cone(th, t) for th in np.linspace(0, 2 * math.pi, 24, endpoint=False) for t in np.linspace(0, 0.9, 10)]
assert min(np.linalg.norm(p - q) for i, p in enumerate(pts) for q in pts[i + 1:]) > 1e-3
ALT = ("Two panels. (a) Two circles side by side that touch at one point, marked with a dot. (b) A cone: a circle at "
       "the base, drawn solid in front and dashed behind, and segments from the circle up to a single apex point, with "
       "two circles of latitude between.")


@figure("g1-spq-wedge", size=(FULL, 1.8), panels=2, view=(-60, 20), alt=ALT)
def wedge(a, b):
    a.view(-2.3, 2.3, -1.25, 1.25)
    a.circle(C1, 1.0, color="accent", width=1.3)
    a.circle(C2, 1.0, color="ink", width=1.3)
    a.point((0, 0), r=1.8)
    a.label((0, 0.62), "x_0", pos="center", size="footnotesize")
    cam = b.camera
    ts = np.linspace(0, 2 * math.pi, 181)
    for t, col, w in ((0.0, "accent", 1.3), (0.35, "muted", 0.6), (0.7, "muted", 0.6)):
        ring = [cone(th, t) for th in ts]
        runs, cur, side = [], [ring[0]], None
        for p, q in zip(ring[:-1], ring[1:]):
            m = (p + q) / 2
            front = bool(np.array([m[0], m[1], 0.0]) @ cam.eye > 0)
            if side is not None and front != side:
                runs.append((side, cur))
                cur = [p]
            cur.append(q)
            side = front
        runs.append((side, cur))
        for front, run in runs:
            b.path(run, color=col, width=w, dash="solid" if front else "dashed")
    for th in np.linspace(0, 2 * math.pi, 12, endpoint=False):
        p = cone(th, 0)
        if p @ np.array([cam.eye[0], cam.eye[1], 0.0]) > -0.3:
            b.segment(p, cone(th, 1), color="muted", width=0.5)
    b.point(cone(0, 1), r=1.8)
    b.label(cone(0, 1), "apex", pos="right", size="footnotesize", gap=3, math=False)
