"""G4, Chapter 12, fig:lgp-opening.

Three Lie groups. (a) The unit circle with the twelve points e^{2 pi i k/12}, the cyclic subgroup of order 12, and
the point 1 marked. (b) The unit quaternions S^3 through the stereographic projection from -1, which sends
a + bi + cj + dk to (b, c, d)/(1 + a). The curves are the cosets q S^1 of the circle subgroup cos t + sin t i, for
q = cos(alpha) + sin(alpha)(cos(phi) j + sin(phi) k) with alpha in {5 pi/16, 7 pi/16} and six values of phi: Hopf
circles, two rings of linked curves. The picture is turned so that the b-axis, the image of the coset S^1 itself,
is vertical, and panel (b) is seen from a
higher camera so that no circle is seen edge on. (c) SO(3) as the ball of radius pi: a few great circles of the boundary sphere,
the centre I, and the points pi n and -pi n of one diameter in one colour, the same rotation.

The program checks that each coset lies on S^3 and closes up, that two cosets from different rings are linked once
(the Gauss integral is +1 or -1), that the twelve points form a group under multiplication, and that the rotations
by pi about n and about -n agree.
"""

import math

import numpy as np

from g4kit import Scene, linking, rotation, sphere
from mhb.figlib import FULL, Camera, figure


def qmul(p, q):
    """The product of two quaternions a + bi + cj + dk, as arrays (a, b, c, d)."""
    a, b, c, d = p
    e, f, g, h = q
    return np.array([a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g,
                     a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e])


def stereo(q):
    """The stereographic projection of S^3 from -1, (b, c, d)/(1 + a), drawn with the b-axis vertical, and panel (b) is seen from a
higher camera so that no circle is seen edge on."""
    return np.array((q[2], q[3], q[1])) / (1 + q[0])


def chunks(s, pts, k=6, **style):
    """A curve added to the scene in pieces of k segments, each in its place in the depth order."""
    pts = np.asarray(pts, float)
    for i in range(0, len(pts) - 1, k):
        piece = pts[i:i + k + 1]
        s.items.append((s.depth(piece.mean(axis=0)) + 0.03, "path", (list(piece), style)))


ROOTS = [np.exp(2j * math.pi * k / 12) for k in range(12)]
for z in ROOTS:
    for w in ROOTS:
        assert min(abs(z * w - r) for r in ROOTS) < 1e-12
TS = np.linspace(0, 2 * math.pi, 97)
RINGS = []
for alpha, shift in ((5 * math.pi / 16, 0.0), (7 * math.pi / 16, math.pi / 6)):
    ring = []
    for m in range(6):
        phi = shift + m * math.pi / 3
        q = np.array([math.cos(alpha), 0.0, math.sin(alpha) * math.cos(phi), math.sin(alpha) * math.sin(phi)])
        pts = [qmul(q, (math.cos(t), math.sin(t), 0.0, 0.0)) for t in TS]
        assert all(abs(np.linalg.norm(p) - 1) < 1e-12 for p in pts)
        assert np.allclose(pts[0], pts[-1])
        ring.append(np.array([stereo(p) for p in pts]))
    RINGS.append(ring)
assert abs(abs(linking(RINGS[0][0], RINGS[1][0])) - 1) < 0.02
assert abs(abs(linking(RINGS[0][0], RINGS[0][2])) - 1) < 0.02
N = np.array([0.87, 0.5, 0.15])
N /= np.linalg.norm(N)
assert np.allclose(rotation(N, math.pi), rotation(-N, math.pi))
ALT = ("Three panels. On the left, a circle with twelve evenly spaced dots. In the middle, twelve round loops in "
       "space, in two rings of six, every loop passing through the others like links of a chain. On the right, a "
       "ball drawn by three circles, with its centre marked and two opposite points on its surface in the same "
       "colour, joined by a dashed diameter.")


@figure("g4-lgp-opening", size=(FULL, 2.0), panels=3, ratios=(1, 1.25, 1), view=(-60, 30), share=False, alt=ALT)
def opening(a, b, c):
    a.circle((0, 0), 1.0, color="series1", width=0.9)
    a.path([(-1.25, 0), (1.25, 0)], color="light", width=0.4)
    a.path([(0, -1.25), (0, 1.25)], color="light", width=0.4)
    for k, z in enumerate(ROOTS):
        a.point((z.real, z.imag), r=1.6, color="ink" if k == 0 else "series1")
    a.label((1.0, 0.0), "1", pos="right", size="footnotesize")
    a.label((ROOTS[1].real, ROOTS[1].imag), r"e^{2\pi i/12}", pos="right", size="footnotesize", gap=4)
    b.camera = Camera(-60, 60)
    s = Scene(b)
    for ring, col in zip(RINGS, ("series1", "series2")):
        for curve in ring:
            chunks(s, curve, color=col, width=0.8)
    s.draw()
    s = Scene(c)
    R = math.pi
    for u0, v0, axis in ((0.0, 0.0, "eq"), (0.0, 0.0, "m1"), (math.pi / 2, 0.0, "m2")):
        ts = np.linspace(0, 2 * math.pi, 121)
        if axis == "eq":
            pts = [sphere(t, 0.0, R) for t in ts]
        elif axis == "m1":
            pts = [R * np.array([math.cos(t), 0.0, math.sin(t)]) for t in ts]
        else:
            pts = [R * np.array([0.0, math.cos(t), math.sin(t)]) for t in ts]
        s.curve(pts, color="muted", width=0.5)
    s.curve([-R * N, R * N], color="series3", width=0.7, dash="dashed", bias=0.2)
    s.dot(R * N, r=0.14, color="series3", bias=0.5)
    s.dot(-R * N, r=0.14, color="series3", bias=0.5)
    s.dot(np.zeros(3), r=0.12, color="ink", bias=0.5)
    s.draw()
    c.label(np.zeros(3), "I", pos="below right", size="footnotesize")
    c.label(R * N, r"\pi\mathbf{n}", pos="right", color="series3", size="footnotesize")
    c.label(-R * N, r"-\pi\mathbf{n}", pos="left", color="series3", size="footnotesize")
