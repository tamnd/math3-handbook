"""G10, Chapter 1, fig:hhgp-relative. The cubes of def:hhgp-relative.

Left: the square I^2 for pi_2(X, A, x_0); the bottom edge I^1 x 0 goes into A (first series colour), and the other
three edges form J^1, which goes to x_0. Right: the cube I^3 for pi_3(X, A, x_0) in an orthographic view; the bottom
face I^2 x 0 goes into A, and the other five faces form J^2. An edge is drawn dashed when both faces that meet at it
face away from the eye. The program checks the visibility of the faces and that J^1 is the closure of the boundary
less the bottom edge.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

AZ, EL = math.radians(-35), math.radians(22)
TOWARD = np.array([math.sin(AZ) * math.cos(EL), -math.cos(AZ) * math.cos(EL), math.sin(EL)])
RIGHT = np.array([math.cos(AZ), math.sin(AZ), 0.0])
UP = np.cross(TOWARD, RIGHT)
assert abs(RIGHT @ TOWARD) < 1e-12 and UP[2] > 0


def proj(p):
    p = np.asarray(p, dtype=float)
    return (float(p @ RIGHT), float(p @ UP))


V = list(itertools.product((0, 1), repeat=3))
EDGES = [(p, q) for p, q in itertools.combinations(V, 2) if sum(a != b for a, b in zip(p, q)) == 1]
assert len(EDGES) == 12
# the faces: (axis, value), with outward normal +-e_axis
FACES = [(k, v) for k in range(3) for v in (0, 1)]


def normal(face):
    k, v = face
    n = np.zeros(3)
    n[k] = 1 if v == 1 else -1
    return n


def on(face, p):
    return p[face[0]] == face[1]


FRONT = {f: bool(normal(f) @ TOWARD > 0) for f in FACES}
assert not FRONT[(2, 0)] and FRONT[(2, 1)]   # the bottom face looks down, the top face up to the eye
HIDDEN = [e for e in EDGES if not any(FRONT[f] for f in FACES if on(f, e[0]) and on(f, e[1]))]
assert len(HIDDEN) == 3   # the three edges at the far lower corner
BOTTOM = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]

# J^1 is the closure of the boundary of I^2 less the bottom edge: the left, top and right edges
SQ_J = [((0, 0), (0, 1)), ((0, 1), (1, 1)), ((1, 1), (1, 0))]

ALT = ("Two pictures. Left: a square whose bottom edge is thick and coloured, with the label I one times zero goes to A, while "
       "the other three edges are thick and black, with the label J one goes to x zero. Right: a cube seen from "
       "above and in front, with its bottom face tinted in the same colour and labelled I two times zero goes to A; the other "
       "five faces form J two, which goes to x zero. Three edges at the far lower corner are dashed.")


@figure("g10-hhgp-relative", size=(FULL * 0.85, 1.95), panels=2, share=False, alt=ALT)
def plot(a, b):
    a.segment((0, 0), (1, 0), color="series1", width=2.0)
    for p, q in SQ_J:
        a.segment(p, q, color="ink", width=1.6)
    a.label((0.5, 0), r"I^1 \times 0 \to A", pos="below", gap=4)
    a.label((0.5, 1), r"J^1 \to x_0", pos="above", gap=4)
    a.view(-0.2, 1.2, -0.4, 1.4)

    b.region([proj(p) for p in BOTTOM], color="series1", k=0.8)
    for e in EDGES:
        p, q = e
        col = "series1" if p[2] == 0 and q[2] == 0 else "ink"
        w = 1.6 if col == "series1" else 1.0
        b.segment(proj(p), proj(q), color=col, width=w, dash="dashed" if e in HIDDEN else "solid")
    low = min(proj(p)[1] for p in BOTTOM)
    top = max(proj(p)[1] for p in V)
    xmid = proj((1, 0, 0))[0]
    b.label((xmid, low), r"I^2 \times 0 \to A", pos="below", gap=4)
    b.label((proj((0.5, 0.5, 1))[0], top), r"J^2 \to x_0", pos="above", gap=4)
    xs = [proj(p)[0] for p in V]
    b.view(min(xs) - 0.5, max(xs) + 0.5, low - 0.45, top + 0.45)
