"""G2, Chapter 1, fig:hax-saccheri. A Saccheri quadrilateral in three geometries.

ABCD has right angles at A and B and equal legs AD and BC. (a) In the Euclidean plane it is a rectangle. (b) In the
Poincare disc (Chapter 11) the legs are arcs of circles orthogonal to the unit circle that meet the diameter at right
angles, the summit DC is such an arc too, and the summit angles are acute. (c) On the sphere (Chapter 7), with the
base on the equator and the legs on meridians, the summit is an arc of a great circle and the summit angles are
obtuse. The program computes the arcs and checks the angles.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

# (b) the disc. Base A = (-a, 0), B = (a, 0); the left leg lies on the circle with centre (-a - r, 0), orthogonal
# to the unit circle: (a + r)^2 = 1 + r^2.
a = 0.42
r = (1 - a * a) / (2 * a)
cL = np.array([-a - r, 0.0])
assert abs(np.linalg.norm(cL) ** 2 - (1 + r * r)) < 1e-12
phi = math.radians(34)
Dh = cL + r * np.array([math.cos(phi), math.sin(phi)])
Ch = np.array([-Dh[0], Dh[1]])
assert np.linalg.norm(Dh) < 1
k = (Dh @ Dh + 1) / (2 * Dh[1])                     # the summit circle has centre (0, k), orthogonal to the unit circle
Rs = math.sqrt(k * k - 1)
assert abs(np.linalg.norm(Dh - np.array([0, k])) - Rs) < 1e-12
down_leg = np.array([math.sin(phi), -math.cos(phi)])          # at D, toward A along the leg
psiD = math.atan2(Dh[1] - k, Dh[0])
to_C = np.array([-math.sin(psiD), math.cos(psiD)])            # at D, toward C along the summit
summit_h = math.degrees(math.acos(down_leg @ to_C))
assert summit_h < 89, summit_h


# (c) the sphere, seen from the direction v = (0, sin e, cos e).
e = math.radians(18)
RIGHT, UP, V = np.array([1, 0, 0]), np.array([0, math.cos(e), -math.sin(e)]), np.array([0, math.sin(e), math.cos(e)])


def sph(lat, lon):
    lat, lon = math.radians(lat), math.radians(lon)
    return np.array([math.cos(lat) * math.sin(lon), math.sin(lat), math.cos(lat) * math.cos(lon)])


def scr(p):
    return np.array([p @ RIGHT, p @ UP])


def slerp(p, q, n=40):
    w = math.acos(np.clip(p @ q, -1, 1))
    return [(math.sin((1 - t) * w) * p + math.sin(t * w) * q) / math.sin(w) for t in np.linspace(0, 1, n)]


LON, LAT = 38, 42
As, Bs, Ds, Cs = sph(0, -LON), sph(0, LON), sph(LAT, -LON), sph(LAT, LON)
north = np.array([0, 1, 0])
down = -(north - (north @ Ds) * Ds)                          # at D, toward A along the meridian
along = Cs - (Cs @ Ds) * Ds                                  # at D, toward C along the great circle
summit_s = math.degrees(math.acos(down @ along / (np.linalg.norm(down) * np.linalg.norm(along))))
assert summit_s > 91, summit_s
assert all(p @ V > 0 for p in slerp(Ds, Cs) + slerp(As, Bs) + [Ds, Cs])

ALT = ("Three panels, each with a four-sided figure ABCD with right angles at the base corners A and B and equal "
       "sides AD and BC. Left: in the plane it is a rectangle. Middle: in a disc, the sides are circular arcs that "
       "bend outward, and the angles at C and D are less than right angles. Right: on a sphere, the base lies on the "
       "equator, the sides on two meridians, and the top is an arc of a great circle; the angles at C and D are more "
       "than right angles.")


def marks(c, A, B, C, D, label, top="above"):
    c.point(A, "A", pos="below left")
    c.point(B, "B", pos="below right")
    c.point(C, "C", pos=top + " right")
    c.point(D, "D", pos=top + " left")
    c.label((A + B) / 2, label, pos="below", math=False, size="footnotesize", gap=9)


@figure("g2-hax-saccheri", size=(FULL, 2.0), panels=3, share=False, alt=ALT)
def saccheri(p, q, s):
    A, B, C, D = np.array([0, 0.0]), np.array([1.3, 0.0]), np.array([1.3, 0.9]), np.array([0, 0.9])
    p.polygon([A, B, C, D], width=1.1)
    p.region([A, B, C, D], color="accent")
    for v, x, y in ((A, B, D), (B, C, A), (C, D, B), (D, A, C)):
        p.right_angle(v, x, y)
    p.equal_marks(A, D)
    p.equal_marks(B, C)
    marks(p, A, B, C, D, "plane")

    q.circle((0, 0), 1, color="muted")
    q.segment((-1, 0), (1, 0), color="muted", dash="dashed")
    Ah, Bh = np.array([-a, 0.0]), np.array([a, 0.0])
    q.segment(Ah, Bh, width=1.1)
    q.arc(cL, r, 0, math.degrees(phi), width=1.1)
    q.arc(np.array([a + r, 0.0]), r, 180 - math.degrees(phi), 180, width=1.1)
    q.arc((0, k), Rs, math.degrees(psiD), math.degrees(math.atan2(Ch[1] - k, Ch[0])), width=1.1, color="accent")
    q.right_angle(Ah, Bh, Ah + np.array([0, 0.3]))
    q.right_angle(Bh, Bh + np.array([0, 0.3]), Ah)
    marks(q, Ah, Bh, Ch, Dh, "disc", top="below")  # above C and D runs the circle

    s.circle((0, 0), 1, color="muted")
    eq_front = [scr(sph(0, t)) for t in range(-90, 91, 3)]
    eq_back = [scr(sph(0, t)) for t in range(90, 271, 3)]
    s.path(eq_back, color="muted", dash="dotted")
    s.path(eq_front, color="muted")
    s.path([scr(x) for x in slerp(As, Bs)], width=1.1)
    s.path([scr(sph(t, -LON)) for t in np.linspace(0, LAT, 30)], width=1.1)
    s.path([scr(sph(t, LON)) for t in np.linspace(0, LAT, 30)], width=1.1)
    s.path([scr(x) for x in slerp(Ds, Cs)], width=1.1, color="accent")
    marks(s, scr(As), scr(Bs), scr(Cs), scr(Ds), "sphere")
