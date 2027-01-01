"""G10, Chapter 2, fig:fibr-stiefel. The bundle V_2(R^3) -> S^2, (v1, v2) -> v2.

The unit sphere is seen in an orthographic view with azimuth -35 and elevation 20 degrees: its outline is a circle
and its equator an ellipse, with the back half dashed. At three points v2 of the front half the fibre, the circle
of unit tangent vectors v1 at v2, is drawn at the scale 0.32 around the point, and one vector v1 of it is drawn as
an arrow at the same scale. The program checks that the three points face the eye, that each fibre circle is made
of unit vectors orthogonal to v2, and that each drawn vector v1 lies on its circle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AZ, EL = math.radians(-35), math.radians(20)
RIGHT = np.array([math.cos(AZ), math.sin(AZ), 0.0])
TOWARD = np.array([math.sin(AZ) * math.cos(EL), -math.cos(AZ) * math.cos(EL), math.sin(EL)])
UP = np.cross(TOWARD, RIGHT)
assert abs(RIGHT @ TOWARD) < 1e-12 and UP[2] > 0
SCALE = 0.32


def proj(p):
    p = np.atleast_2d(np.asarray(p, dtype=float))
    return np.stack([p @ RIGHT, p @ UP], axis=1)


def sph(lon, lat):
    lon, lat = math.radians(lon), math.radians(lat)
    return np.array([math.cos(lat) * math.cos(lon), math.cos(lat) * math.sin(lon), math.sin(lat)])


def frame(v):
    """Two unit vectors that span the tangent plane of the sphere at v."""
    e1 = np.cross(v, [0.0, 0.0, 1.0])
    e1 /= np.linalg.norm(e1)
    return e1, np.cross(v, e1)


POINTS = [sph(-95, 45), sph(-160, 25), sph(-110, -25)]
A = np.linspace(0, 2 * math.pi, 145)
FIBRES, VECS = [], []
for v in POINTS:
    assert v @ TOWARD > 0.25
    e1, e2 = frame(v)
    circ = np.cos(A)[:, None] * e1 + np.sin(A)[:, None] * e2
    assert np.allclose(np.linalg.norm(circ, axis=1), 1) and np.allclose(circ @ v, 0)
    v1 = math.cos(0.6) * e1 + math.sin(0.6) * e2
    assert abs(np.linalg.norm(v1) - 1) < 1e-12 and abs(v1 @ v) < 1e-12
    FIBRES.append(v + SCALE * circ)
    VECS.append((v, v + SCALE * v1))

EQ = np.stack([np.cos(A), np.sin(A), 0 * A], axis=1)
FRONT_EQ = EQ @ TOWARD >= 0

ALT = ("A sphere drawn as a circle, with its equator as an ellipse whose back half is dashed. At three points on "
       "the front of the sphere a small coloured circle lies flat against the surface, like a ring laid on a "
       "ball, and an arrow from the point to the ring shows one unit tangent vector v one. One point carries the "
       "label v two and its ring the label p inverse of v two.")


@figure("g10-fibr-stiefel", size=(FULL * 0.6, FULL * 0.6 * 0.85), alt=ALT)
def plot(c):
    c.circle((0, 0), 1.0, color="ink", width=0.9)
    q = proj(EQ)
    for k in range(len(EQ) - 1):
        front = FRONT_EQ[k] and FRONT_EQ[k + 1]
        c.segment(q[k], q[k + 1], color="muted", width=0.5, dash="solid" if front else "dashed")
    for f in FIBRES:
        c.path(proj(f), color="series1", width=1.3)
    for v, tip in VECS:
        c.arrow(proj(v)[0], proj(tip)[0], color="series2", width=0.9)
        c.point(proj(v)[0], r=1.5)
    v0 = POINTS[0]
    c.label(proj(v0)[0], "v_2", pos="right", gap=3, size="footnotesize")
    c.label(proj(VECS[0][1])[0], "v_1", pos="below left", gap=2, size="footnotesize")
    top = proj(FIBRES[0])[np.argmax(proj(FIBRES[0])[:, 1])]
    c.label(top, r"p^{-1}(v_2)", pos="above", gap=3, size="footnotesize")
    c.label((0.75, -0.75), "S^2", pos="below right", gap=3)
    c.view(-1.25, 1.25, -1.2, 1.25)
