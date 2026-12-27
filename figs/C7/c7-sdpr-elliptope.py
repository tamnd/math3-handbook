"""C7, Chapter 11, fig:sdpr-elliptope. The positive semidefinite 3 x 3 matrices with ones on the diagonal.

The surface is (cos a, cos b, cos(a - b)): the matrices of rank 1 and 2. The program checks that the determinant is 0
there, that the four marked points have rank 1, and that the six segments between them lie on the surface."""

import math

import numpy as np
from mhb.figlib import WIDE, figure
from mhb.figlib.space import Camera

CAM = Camera(-52, 20)
CORNERS = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]


def det(p):
    x, y, z = p
    return 1 + 2 * x * y * z - x * x - y * y - z * z


def eig(p):
    x, y, z = p
    return np.linalg.eigvalsh([[1, x, y], [x, 1, z], [y, z, 1]])


def outward(p):
    x, y, z = p
    return np.array([x - y * z, y - x * z, z - x * y])


for p in CORNERS:
    assert np.allclose(eig(p), [0, 0, 3])
SEGMENTS = [(CORNERS[i], CORNERS[j]) for i in range(4) for j in range(i)]
FRONT = [bool(outward((np.array(p) + np.array(q)) / 2) @ CAM.eye > 0) for p, q in SEGMENTS]
for p, q in SEGMENTS:
    for t in np.linspace(0, 1, 11):
        m = (1 - t) * np.array(p) + t * np.array(q)
        assert abs(det(m)) < 1e-12 and eig(m)[0] > -1e-12


def flat(p):
    return tuple(CAM.project(np.array(p, float)))


def hull(pts):
    pts = sorted(set((round(x, 6), round(y, 6)) for x, y in pts))

    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                    - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


def runs(curve):
    """The visible parts of a curve on the surface."""
    out, part = [], []
    for p in curve:
        if outward(p) @ CAM.eye >= -1e-9:
            part.append(flat(p))
        elif part:
            out.append(part)
            part = []
    return [r for r in out + [part] if len(r) > 1]


SURFACE = [(math.cos(a), math.cos(b), math.cos(a - b)) for a in np.linspace(0, math.pi, 61)
           for b in np.linspace(0, 2 * math.pi, 121)]
assert max(abs(det(p)) for p in SURFACE) < 1e-12

assert FRONT.count(True) == 3
ALT = ("A solid body like a tetrahedron with round, blown-up faces, inside a cube with thin edges. The body touches four "
       "corners of the cube, which are marked and have the labels (1, 1, 1), (1, -1, -1), (-1, 1, -1) and (-1, -1, 1). "
       "Six straight segments join the four points on the surface, three in front and three dashed ones behind. Thin "
       "curves on the front show that the surface between the segments is curved.")


@figure("c7-sdpr-elliptope", size=(4.2, 3.2), alt=ALT)
def elliptope(c):
    cube = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    for p in cube:
        for q in cube:
            if p < q and sum(s != t for s, t in zip(p, q)) == 1:
                c.segment(flat(p), flat(q), color="light", width=0.6)
    c.polygon(hull([flat(p) for p in SURFACE]), fill="accent!14", color="muted", width=0.8)
    for k in range(1, 12):
        a = math.pi * k / 12
        for axis in range(3):
            curve = [(math.cos(a), math.cos(b), math.cos(a - b)) for b in np.linspace(0, 2 * math.pi, 241)]
            curve = [np.roll(p, axis) for p in curve]
            for part in runs(curve):
                if axis == 0:
                    c.polyline(part, color="accent", width=0.35)
    for p, q in SEGMENTS:
        m = (np.array(p) + np.array(q)) / 2
        front = outward(m) @ CAM.eye > 0
        c.segment(flat(p), flat(q), color="ink" if front else "muted", width=1.1 if front else 0.7,
                  dash="solid" if front else "dashed")
    for p, pos in zip(CORNERS, ("right", "below", "right", "left")):
        c.point(flat(p), "(%d, %d, %d)" % p, pos=pos, color="ink", r=2.2)
    for p, name, pos in (((0, -1, -1), "x_{12}", "below"), ((1, 0, -1), "x_{13}", "below"), ((-1, -1, 0), "x_{23}", "left")):
        c.label(flat(p), name, pos=pos)
