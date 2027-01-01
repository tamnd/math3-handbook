"""F12, Chapter 7, fig:rena-cube. Cardano's cut of the cube (Ars Magna 1545, fol. 29v) for x^3 + 6x = 20: the cube of
side u = x + v with x = 2 and v = sqrt(3) - 1, cut by three planes into eight boxes, drawn a little apart. One box is
the cube of side x, one the cube of side v, three have the edges x, x, v and three have x, v, v. The cube of side x
sits at the near lower corner and the cube of side v at the far upper corner, so that seven boxes show. The program
checks that uv = p/3 = 2 and u^3 - v^3 = 20, that the volumes add up to u^3, that the six middle boxes have the
volume 3uvx, and that the one box that shows no face to the eye has the edges x, v, v. It draws only the faces
that face the eye, and it leaves out the hidden box."""
import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402
from mhb.figlib.space import Camera  # noqa: E402

x = 2.0
v = math.sqrt(3) - 1
u = x + v
assert math.isclose(u * v, 2.0) and math.isclose(u ** 3 - v ** 3, 20.0)
GAP = 0.22
VIEW = (-58.0, 24.0)
cam = Camera(*VIEW)
EYE = cam.eye

# On the two horizontal axes the part of length x lies on the side of the eye; on the vertical axis it lies at the
# bottom, away from the eye, which looks from above.
assert EYE[2] > 0 and all(abs(e) > 1e-9 for e in EYE)
NEAR = [EYE[0] > 0, EYE[1] > 0, False]
PARTS = []
for d in range(3):
    if NEAR[d]:
        PARTS.append({"x": (v + GAP, u + GAP), "v": (0.0, v)})
    else:
        PARTS.append({"x": (0.0, x), "v": (x + GAP, u + GAP)})

BOXES = []
for kinds in itertools.product("xv", repeat=3):
    lo = np.array([PARTS[d][kinds[d]][0] for d in range(3)])
    hi = np.array([PARTS[d][kinds[d]][1] for d in range(3)])
    BOXES.append(("".join(sorted(kinds)), lo, hi))

vol = {k: float(np.prod(hi - lo)) for k, lo, hi in BOXES}
total = sum(float(np.prod(hi - lo)) for _, lo, hi in BOXES)
assert math.isclose(total, u ** 3)
middle = sum(float(np.prod(hi - lo)) for k, lo, hi in BOXES if k in ("vxx", "vvx"))
assert math.isclose(middle, 3 * u * v * x)
assert [k for k, _, _ in BOXES].count("vxx") == 3 and [k for k, _, _ in BOXES].count("vvx") == 3
# A box shows a face to the eye when it touches the outer face of the cube on the side of the eye on some axis.
SIDE = [u + GAP if EYE[d] > 0 else 0.0 for d in range(3)]
hidden = [k for k, lo, hi in BOXES if not any(math.isclose(hi[d] if EYE[d] > 0 else lo[d], SIDE[d]) for d in range(3))]
assert hidden == ["vvx"]

COLOR = {"xxx": ("series1", 0.6), "vxx": ("series2", 0.75), "vvx": ("series3", 0.75), "vvv": ("series4", 0.55)}


def faces(lo, hi):
    """The faces of the box that face the eye: on the axis d, the face at hi when EYE[d] > 0 and at lo when
    EYE[d] < 0. The other three faces lie behind the box and would only be covered again."""
    a = [lo, hi]
    out = []
    for d in range(3):
        for s in ((1,) if EYE[d] > 0 else (0,)):
            e, f = [k for k in range(3) if k != d]
            quad = []
            for i, j in ((0, 0), (1, 0), (1, 1), (0, 1)):
                p = np.zeros(3)
                p[d], p[e], p[f] = a[s][d], a[i][e], a[j][f]
                quad.append(p)
            out.append(np.array(quad))
    return out


ALT = ("A cube seen from above and cut by three planes into eight boxes that stand a little apart. The large "
       "dark cube of side x is at the near lower corner, the small cube of side v at the far upper corner. Three "
       "flat boxes with the edges x, x and v and three long boxes with the edges x, v and v fill the rest; one long "
       "box is hidden. The lower edges and a vertical edge are marked x and v.")


def edge_labels(d, at):
    """The midpoints of the two parts of the edge of the whole cube along the axis d through the point at."""
    out = []
    for k in ("x", "v"):
        p = np.array(at, float)
        p[d] = sum(PARTS[d][k]) / 2
        out.append((k, p))
    return out


# The lower edges toward the eye, and the left one of the two vertical edges on the outline.
LOW = np.array([SIDE[0], SIDE[1], 0.0])
VERT = min(([SIDE[0], u + GAP - SIDE[1], 0.0], [u + GAP - SIDE[0], SIDE[1], 0.0]), key=lambda p: cam.project(p)[0])


def out_angle(d, at):
    """The direction in degrees, on the page, that is square to the edge along the axis d through the point at and
    points away from the middle of the cube, so that a label there stays off the edge."""
    a, b = np.array(at, float), np.array(at, float)
    a[d], b[d] = 0.0, u + GAP
    pa, pb = cam.project(a), cam.project(b)
    t = (pb - pa) / np.linalg.norm(pb - pa)
    n = np.array([-t[1], t[0]])
    if n @ ((pa + pb) / 2 - cam.project(np.full(3, (u + GAP) / 2))) < 0:
        n = -n
    return math.degrees(math.atan2(n[1], n[0]))


@figure("f12-rena-cube", size=(3.0, 2.8), view=VIEW, alt=ALT)
def draw(c):
    for k, lo, hi in BOXES:
        col, t = COLOR[k]
        if k == "vvx" and not any(math.isclose(hi[d] if EYE[d] > 0 else lo[d], SIDE[d]) for d in range(3)):
            continue  # the hidden box: every face of it toward the eye lies behind other boxes
        for q in faces(lo, hi):
            c.polygon3(q, fill=col, k=t, opacity=1.0, edge="ink", width=style.CONSTR)
    for d in (0, 1):
        for k, p in edge_labels(d, LOW):
            c.label(p, k, pos=out_angle(d, LOW), gap=3.0)
    for k, p in edge_labels(2, VERT):
        c.label(p, k, pos="left")
