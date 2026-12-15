"""N2, Chapter 15, fig:sg-gauss-box.

The box [0, 2] x [0, 1.4] x [0, 1] with the outward unit normal at the centre of each face, at length 0.5, and the
line y = 0.35, z = 0.3 parallel to the x_1-axis, from x = -0.7 to x = 2.7. The normals of the two faces x = 0 and x
= 2 are labelled -e_1 and e_1.

The method: the program finds the three faces that face the eye, draws the hidden edges dashed, the normals of the
hidden faces and the part of the line inside the box under the visible faces, which are a little transparent, and
then the visible normals, the visible edges and the outer parts of the line on top. It checks that each normal is a
unit vector orthogonal to its face and points away from the centre of the box, and that the six faces split into
three visible and three hidden ones, in opposite pairs.
"""

import itertools

import numpy as np

from mhb.figlib import figure, tint

VIEW = (-60, 22)
LO, HI = np.array([0.0, 0.0, 0.0]), np.array([2.0, 1.4, 1.0])
CENTRE = (LO + HI) / 2
LEN = 0.5


def faces():
    out = []
    for i in range(3):
        for side, val in ((-1, LO[i]), (1, HI[i])):
            j, k = [m for m in range(3) if m != i]
            pts = []
            for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
                p = np.zeros(3)
                p[i] = val
                p[j] = (LO[j], HI[j])[a]
                p[k] = (LO[k], HI[k])[b]
                pts.append(p)
            n = np.zeros(3)
            n[i] = side
            out.append((pts, n))
    return out


FACES = faces()
for pts, n in FACES:
    m = np.mean(pts, axis=0)
    assert abs(np.linalg.norm(n) - 1) < 1e-12 and (m - CENTRE) @ n > 0
    for p, q in itertools.combinations(pts, 2):
        assert abs((q - p) @ n) < 1e-12
ALT = ("A box drawn in space with its hidden edges dashed. From the middle of each face an arrow points straight "
       "out of the box; the arrows on the three hidden faces show dimmed. A line parallel to the long side of the "
       "box enters it through the back face, marked minus e1, and leaves through the front face, marked e1.")


@figure("n2-gauss-box", size=(3.0, 2.3), view=VIEW, alt=ALT)
def gauss_box(c):
    cam = c.camera
    vis = [(pts, n) for pts, n in FACES if n @ cam.eye > 0]
    hid = [(pts, n) for pts, n in FACES if n @ cam.eye <= 0]
    assert len(vis) == 3 and all(any(np.allclose(n, -m) for _, m in hid) for _, n in vis)
    corners = [np.array(p) for p in itertools.product(*zip(LO, HI))]
    edges = [(p, q) for p, q in itertools.combinations(corners, 2) if np.count_nonzero(p != q) == 1]

    def shown(p, q):
        return any(all(any(np.allclose(x, y) for y in pts) for x in (p, q)) for pts, _ in vis)

    for p, q in edges:
        if not shown(p, q):
            c.path([p, q], color="muted", width=0.5, dash="dashed")
    for pts, n in hid:
        m = np.mean(pts, axis=0)
        c.path([m, m + LEN * n], color="accent", width=0.9, arrow="->")
    y, z = 0.35, 0.3
    c.path([(0, y, z), (2, y, z)], color="ink", width=0.7, dash="dashed")
    for pts, n in vis:
        k = 0.78 + 0.08 * float(np.argmax(np.abs(n)))
        c.path(cam.project(np.array(pts)), color=None, closed=True, fill=tint("accent", k), opacity=0.82)
    for pts, n in vis:
        m = np.mean(pts, axis=0)
        c.path([m, m + LEN * n], color="accent", width=1.0, arrow="->")
    for p, q in edges:
        if shown(p, q):
            c.path([p, q], color="ink", width=0.9)
    c.path([(-0.7, y, z), (0, y, z)], color="ink", width=0.7)
    c.path([(2, y, z), (2.7, y, z)], color="ink", width=0.7, arrow="->")
    c.label(np.array([2 + LEN, 0.7, 0.5]), r"\mathbf{e}_1", pos="below right", color="accent")
    c.label(np.array([-LEN, 0.7, 0.5]), r"-\mathbf{e}_1", pos="above left", color="accent")
