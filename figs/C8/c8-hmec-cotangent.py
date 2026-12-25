"""C8, Chapter 7, fig:hmec-cotangent. The phase space T^*S^1 of the pendulum with levels of H = p^2/2 - cos q.

The angle q goes around the cylinder and p is the height. The region inside the separatrix p = +-2 cos(q/2) is shaded.
The program asserts the levels (in hmeckit) and that the area of the shaded region in (q, p) is 16.
"""

import math

import numpy as np
from hmeckit import Scene, area, cylinder_curve, down, grid, rotation, separatrix, swing

from mhb.figlib import figure, style
from mhb.figlib.tikz import tint

up = separatrix(4000)
assert abs(abs(area(up + down(up))) - 16) < 1e-4
PS, TOP = 0.5, 3.0
BACK = grid(lambda u, v: np.array([math.sin(u), -math.cos(u), PS * v]), -math.pi, math.pi, -TOP, TOP, 60, 6)
ALT = ("A vertical cylinder. A shaded region on it is widest at the front and ends in one point at the back. Closed "
       "curves around the front point lie in the region. One curve above it and one below it go around the cylinder.")


@figure("c8-hmec-cotangent", size=(3.3, 3.0), view=(-68, 20), alt=ALT)
def cylinder(c):
    s = Scene(c)
    s.surface(BACK, color="muted", edge=None, width=0.0, k=(0.82, 0.94))
    s.draw()
    mid = math.atan2(s.cam.eye[0], -s.cam.eye[1])
    front = np.linspace(mid - math.pi / 2, mid + math.pi / 2, 181)
    edge = [(u, PS * 2 * abs(math.cos(u / 2))) for u in front if abs(u) <= math.pi]
    ring = [(math.sin(u), -math.cos(u), h) for u, h in edge + [(u, -h) for u, h in edge[::-1]]]
    c.path(ring, color=None, closed=True, fill=tint("accent", 0.8))
    us = np.linspace(-math.pi, math.pi, 361)
    for h in (-TOP, TOP):
        cylinder_curve(c, s.cam, [(u, PS * h) for u in us], color="muted", width=style.CONSTR)
    cylinder_curve(c, s.cam, [(0.0, PS * h) for h in np.linspace(-TOP, TOP, 9)], color="muted", width=style.CONSTR)

    def draw(pts, tip, side, **kw):
        z = [(q, PS * p) for q, p in pts]
        cylinder_curve(c, s.cam, z, **kw)
        i = min(range(len(z) - 6), key=lambda j: abs(z[j][0] - tip) + (0 if pts[j][1] * side > 0 else 9))
        xyz = [np.array([math.sin(u), -math.cos(u), h]) for u, h in z[i:i + 6]]
        c.path(xyz, arrow="->", **kw)

    for E in (-0.5, 0.3):
        draw(swing(E), 0.15, 1, color="ink", width=style.VECTOR)
    draw(rotation(1.8), 0.6, 1, color="ink", width=style.VECTOR)
    draw(down(rotation(1.8)), 0.6, -1, color="ink", width=style.VECTOR)
    for pts in (separatrix(), down(separatrix())):
        cylinder_curve(c, s.cam, [(q, PS * p) for q, p in pts], color="accent", width=style.CURVE)
    c.point((0, -1.0, 0), r=1.7)
    c.point((0, 1.0, 0), r=1.7, hollow=True)
    c.arrow((1.18 * math.sin(math.pi / 2 + 0.3), -1.18 * math.cos(math.pi / 2 + 0.3), -0.5),
            (1.18 * math.sin(math.pi / 2 + 0.3), -1.18 * math.cos(math.pi / 2 + 0.3), 0.5), color="ink",
            width=style.VECTOR, label="p", pos="right")
    turn = [(1.0 * math.sin(u), -1.0 * math.cos(u), -PS * TOP - 0.22) for u in np.linspace(0.0, 0.9, 20)]
    c.path(turn, color="ink", width=style.VECTOR, arrow="->")
    c.label(turn[10], "q", pos="below", gap=4)
