"""C17, Chapter 9, fig:cdfr-faces. The cone S^2_+ in the coordinates (a, b, c), resting on the plane c = 0.

The matrix [[a, b], [b, c]] is positive semidefinite exactly when a, c >= 0 and a c >= b^2; the program checks this
against the eigenvalues on a grid. The cone is cut at a + c = 2, where its rim is (1 + cos t, sin t, 1 - cos t). On
the cone, <E_22, X> = c >= 0, and c = 0 forces b = 0: the cone meets the plane c = 0 in the ray a E_11, the face
exposed by E_22. Hidden lines are dashed.
"""

import math

import numpy as np

from _cdfr import Sketch, hull
from mhb.figlib import figure
from mhb.figlib.tikz import tint

for a in np.linspace(-1, 2, 13):
    for b in np.linspace(-1.5, 1.5, 13):
        for c in np.linspace(-1, 2, 13):
            ev = np.linalg.eigvalsh(np.array([[a, b], [b, c]])).min()
            assert (ev >= -1e-12) == (a >= 0 and c >= 0 and a * c >= b * b - 1e-12)
TS = np.linspace(0, 2 * math.pi, 181)
RIM = [np.array([1 + math.cos(t), math.sin(t), 1 - math.cos(t)]) for t in TS]
assert all(abs(p[0] * p[2] - p[1] ** 2) < 1e-12 and abs(p[0] + p[2] - 2) < 1e-12 for p in RIM)
for p in RIM:
    for s in (0.3, 1.0):
        q = s * p
        if abs(q[2]) < 1e-12:
            assert abs(q[1]) < 1e-12


def inside(q):
    a, b, c = q
    return a > 1e-6 and c > 1e-6 and a * c - b * b > 1e-6 and a + c < 2 - 1e-6


SK = Sketch(-62, -12, inside, target=(1.0, 0.0, 0.8))
assert SK.faces_eye(np.array([1.0, 0.0, 1.0]))   # the cap a + c = 2 turns toward the eye
assert SK.faces_eye(np.array([0.0, 0.0, -1.0]))  # the eye is below c = 0, so the ray a E_11 is in view
assert all(SK.visible(p) for p in RIM[::10]) and all(SK.visible((t, 0, 0)) for t in (0.2, 1.0, 1.9))
FLOOR = [(-0.4, -1.3, 0), (2.8, -1.3, 0), (2.8, 1.3, 0), (-0.4, 1.3, 0)]
ALT = ("A cone in space with its tip at the origin, cut off by a slanted plane so that its top is an oval, both "
       "tinted. It stands on a thin translucent plane c = 0, seen a little from below, and touches it along one ray, "
       "the a axis, drawn thick and marked a E_11. Axes a, b and c with arrows start at the origin; their hidden "
       "parts are dashed. An arrow E_22 stands up from the plane, normal to it.")


@figure("c17-cdfr-faces", size=(3.2, 2.6), alt=ALT)
def faces(cv):
    P = SK.P
    cv.region(hull([P(p) for p in RIM] + [P((0, 0, 0))]), color="accent", k=0.85)
    cv.region([P(p) for p in RIM], color="accent", k=0.72)
    cv.path([P(p) for p in RIM], color="ink", width=0.6)
    for t in (math.pi / 2, math.pi, 3 * math.pi / 2):
        rp = np.array([1 + math.cos(t), math.sin(t), 1 - math.cos(t)])
        SK.segment(cv, (0, 0, 0), rp, color="muted", width=0.4, hidden=0.3)
    SK.segment(cv, (0, 0, 0), (0, 0, 2.5), color="muted", width=0.5, hidden=0.4)
    SK.segment(cv, (0, 0, 0), (0, 1.6, 0), color="muted", width=0.5, hidden=0.4)
    SK.segment(cv, (2.0, 0, 0), (3.0, 0, 0), color="muted", width=0.5)
    cv.arrow(P((0, 0, 2.5)), P((0, 0, 2.6)), color="muted", width=0.5)
    cv.arrow(P((0, 1.5, 0)), P((0, 1.6, 0)), color="muted", width=0.5)
    cv.arrow(P((2.9, 0, 0)), P((3.0, 0, 0)), color="muted", width=0.5)
    cv.label(P((3.0, 0, 0)), "a", pos="right", gap=2)
    cv.label(P((0, 1.6, 0)), "b", pos="right", gap=2)
    cv.label(P((0, 0, 2.6)), "c", pos="above", gap=2)
    cv.arrow(P((2.4, -0.9, 0)), P((2.4, -0.9, 0.8)), color="ink", width=0.7)
    cv.label(P((2.4, -0.9, 0.8)), "E_{22}", pos="right", gap=2)
    cv.path([P(q) for q in FLOOR], color="muted", width=0.4, closed=True, fill=tint("muted", 0.8), opacity=0.45,
            layer=2.5)
    cv.path([P((0, 0, 0)), P((2.0, 0, 0))], color="accent", width=1.6, layer=2.7)
    cv.point(P((0, 0, 0)), r=1.4)
    cv.label(P((1.0, 0, 0)), "a E_{11}", pos="below", gap=4, color="accent")
    cv.label(P((2.25, 0.55, 0)), "c = 0", pos="center", size="small")
    cv.label(P((1.3, 0.0, 1.3)), r"\mathbb{S}^2_+", pos="center")
