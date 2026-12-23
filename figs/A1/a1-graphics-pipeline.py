"""A1, Chapter 6, fig:graphics-pipeline. The steps of a renderer: model coordinates, view coordinates, the screen.

(a) The unit cube in its own model coordinates, with one corner at the origin. (b) The model matrix
T(-1.8, -1.6, -5.4) Ry(-20 degrees) S(1.5) places it in front of the camera, a dot at the origin of the view
coordinates; thin rays run from the eight corners to the camera. In this panel the depth axis -z is drawn along the
second axis of the page, so that the camera looks into the page. (c) The perspective matrix with d = 2 and the
division by w draw the cube on the screen. The method: the program builds the 4 by 4 matrices as the Go functions
Translate, RotateY, Scale and Perspective of examples/A1/graphics do, multiplies them, applies the product to each
corner, and checks that the far face (model z = 0) has a smaller image than the near face (model z = 1).
"""

import itertools
import math

import numpy as np
from c6kit import perspective
from c7kit import box

from mhb.figlib import FULL, Camera, figure, style


def linear(m):
    out = np.eye(4)
    out[:3, :3] = m
    return out


def translate(a, b, c):
    out = np.eye(4)
    out[:3, 3] = (a, b, c)
    return out


def rotate_y(t):
    c, s = math.cos(t), math.sin(t)
    return linear([[c, 0, s], [0, 1, 0], [-s, 0, c]])


D = 2.0
MODEL = translate(-1.8, -1.6, -5.4) @ rotate_y(math.radians(-20)) @ linear(np.diag([1.5, 1.5, 1.5]))
CORNERS = {k: np.array(k, float) for k in itertools.product((0, 1), repeat=3)}
VIEWED = {k: (MODEL @ np.append(p, 1.0))[:3] for k, p in CORNERS.items()}
assert all(q[2] < -2 for q in VIEWED.values())                    # the whole cube is in front of the eye
SCREEN = {k: perspective(q, D) for k, q in VIEWED.items()}
NEAR = [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]
FAR = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]


def area(pts):
    return 0.5 * abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])))


assert area([SCREEN[k] for k in FAR]) < 0.9 * area([SCREEN[k] for k in NEAR])
VIEW = (-55, 20)
SIDE = (-35, 25)                      # panel (b) is seen more from the side, so that the depth runs across the page


def page(q):
    """A point of the view coordinates drawn with -z along the second axis of the page and y upward."""
    return np.array([q[0], -q[2], q[1]])


def edges():
    for k in CORNERS:
        for j in range(3):
            if not k[j]:
                yield k, tuple(1 if i == j else k[i] for i in range(3))


ALT = ("(a) A wire cube on axes x, y, z, hidden edges dotted. (b) A dot labelled camera with axes x, y and minus z; "
       "thin rays join it to the corners of the cube, and the face nearest it is shaded. (c) The cube in "
       "perspective, the shaded near face large and the far face small.")


@figure("a1-graphics-pipeline", size=(FULL, 2.0), panels=3, view=VIEW, share=False, ratios=(0.85, 1.3, 0.75), alt=ALT)
def pipeline(a, b, c):
    a.axes3(length=1.6, labels=("x", "y", "z"))
    box(a, (1, 0, 0), (0, 1, 0), (0, 0, 1), VIEW, skip_origin=True)
    b.camera = Camera(*SIDE)
    b.axes3(length=(1.2, 1.6, 1.2), labels=("x", "-z", "y"))
    for it in b.items:  # the rays to the camera cross the label -z
        if it["kind"] == "label" and "-z" in it["text"]:
            it["halo"] = True
    for q in VIEWED.values():
        b.segment3(page(q), (0, 0, 0), color="muted", width=style.CONSTR)
    b.polygon3([page(VIEWED[k]) for k in NEAR], k=0.8, opacity=0.8, edge=None)
    for k, m in edges():
        b.segment3(page(VIEWED[k]), page(VIEWED[m]), color="accent", width=style.VECTOR)
    b.point((0, 0, 0), label="camera", pos="left")
    c.region([SCREEN[k] for k in NEAR], color="accent", k=0.8)
    for k, m in edges():
        near = k[2] == 1 and m[2] == 1
        c.segment(SCREEN[k], SCREEN[m], color="accent", width=style.CURVE if near else style.VECTOR)
    a.caption = "model"
    b.caption = "view"
    c.caption = "screen"
