"""G8, Chapter 10, fig:scc-opening.

(a) A regular dodecahedron with the inradius 1, in a parallel projection. The lower face moved up by 2 along the axis is the
dashed pentagon in the plane of the upper face. A turn by 36 degrees takes it to the upper face, and the corner 1 to 1'.
(b) The section of a dodecahedron by the plane through its centre that is orthogonal to an edge, with two copies turned about
the point of the edge by 116.565 and 233.130 degrees. The gap is 360 - 3 * 116.565 = 10.305 degrees.
"""

import math

import numpy as np

from g8scckit import CORNERS, DIHEDRAL, NORMALS, edges, face
from mhb.figlib import FULL, figure

GAP = 360 - 3 * DIHEDRAL
assert abs(GAP - 10.305) < 1e-3
UP, DOWN = face(0), face(6)
LIFT = [x + np.array([0, 0, 2]) for x in DOWN]


def turn(x, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return np.array([c * x[0] - s * x[1], s * x[0] + c * x[1], x[2]])


for x in LIFT:
    assert min(np.linalg.norm(turn(x, 36) - y) for y in UP) < 1e-9
    assert min(np.linalg.norm(x - y) for y in UP) > 0.4


def section():
    """The section at the edge of the faces 0 and 1: polygon points (u, v) from the edge point, the first side along u."""
    p, q, _, _ = next(e for e in edges() if (e[2], e[3]) == (0, 1))
    m, d = (p + q) / 2, (q - p) / np.linalg.norm(q - p)
    u = np.cross(NORMALS[0], d)
    if u @ m > 0:
        u = -u
    v = -NORMALS[0]
    # clip a large square by the half planes n . x <= 1
    poly = [np.array(z, float) for z in ((-9, -9), (9, -9), (9, 9), (-9, 9))]
    for n in NORMALS:
        a, c = np.array([n @ u, n @ v]), 1 - n @ m
        if np.linalg.norm(a) < 1e-9:
            continue
        new = []
        for x, y in zip(poly, poly[1:] + poly[:1]):
            sx, sy = a @ x - c, a @ y - c
            if sx <= 1e-9:
                new.append(x)
            if sx * sy < 0 and min(abs(sx), abs(sy)) > 1e-9:
                new.append(x + sx / (sx - sy) * (y - x))
        poly = new
    i = min(range(len(poly)), key=lambda k: np.linalg.norm(poly[k]))
    return poly[i:] + poly[:i]


SEC = section()
assert np.linalg.norm(SEC[0]) < 1e-9
ANG = [math.degrees(math.atan2(z[1], z[0])) for z in (SEC[1], SEC[-1])]
assert abs(min(ANG)) < 1e-6 and abs(max(ANG) - DIHEDRAL) < 1e-6
ALT = ("On the left a dodecahedron with a shaded upper face and a shaded lower face, an arrow along its axis and a dashed "
       "pentagon that is turned against the upper face. On the right three equal polygons around a point, with a thin gap.")


@figure("g8-scc-opening", size=(FULL, 2.6), panels=2, share=False, view=(-72, 24), alt=ALT)
def picture(a, b):
    b.camera = None
    eye = a.camera.eye
    a.region(DOWN, color="series2", k=0.75)
    a.region(UP, color="series1", k=0.75)
    for p, q, f, g in edges():
        seen = max(NORMALS[f] @ eye, NORMALS[g] @ eye) > 0
        a.path([p, q], color="ink" if seen else "muted", width=1.1 if seen else 0.5, dash="solid" if seen else "dashed")
    a.path(DOWN, closed=True, color="series2", width=1.1)
    a.path(LIFT, closed=True, color="series2", width=0.9, dash="densely dashed")
    a.path([(0, 0, -1), (0, 0, 1)], color="muted", width=0.8, arrow="->")
    one = max(DOWN, key=lambda x: x @ a.camera.right)
    i = min(range(5), key=lambda k: np.linalg.norm(DOWN[k] - one))
    a.point(DOWN[i], "1", pos="right", color="series2")
    a.point(LIFT[i], r=1.4, color="series2")
    image = turn(LIFT[i], 36)
    a.point(image, "1'", pos="above right", color="series1")
    a.path([1.0 * turn(LIFT[i], t) * np.array([1.12, 1.12, 1]) for t in np.linspace(3, 32, 12)], color="ink", width=0.8, arrow="->")
    for k, colour in enumerate(("series1", "series2", "series3")):
        r = math.radians(k * DIHEDRAL + GAP / 2 + 90)
        R = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]])
        pts = [R @ z for z in SEC]
        b.region(pts, color=colour, k=0.8)
        b.path(pts, closed=True, color=colour, width=1.1)
        m = r + math.radians(DIHEDRAL / 2)
        b.label((0.62 * math.cos(m), 0.62 * math.sin(m)), r"116.565^\circ", pos="center", size="footnotesize")
    b.point((0, 0), r=1.6)
    top = 1.2
    b.label((0, top), r"10.3^\circ", pos="above", size="footnotesize")
