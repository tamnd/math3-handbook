"""G3, Chapter 9, fig:lgb-triangles.

Three geodesic triangles (def:lgb-geodesic-triangle).
(a) The unit sphere, with the vertices at the north pole and at the points of the equator with the longitudes 0 and
70 degrees. The angles are 70, 90 and 90 degrees, and the area is 7 pi / 18 (thm:lgb-girard).
(b) The cylinder x(u, v) = (cos u, sin u, v) and the image of the plane triangle (0, 0), (2, 0), (1, 1.5) of
ex:lgb-cylinder-triangle. Its sides are an arc of the circle v = 0 and two arcs of helices.
(c) The pseudosphere Phi(u, v) = (cos u / v, sin u / v, psi(log v)) of ex:ccs-pseudosphere-map, with
psi(s) = arcosh(e^s) - sqrt(1 - e^(-2s)), and the image of the half-plane triangle A = (0, 1.5), B = (0, 4),
C = (1.5, 2.5) of ex:lgb-pseudosphere-triangle. The sides AC and BC lie on the half-circles with the centres 25/12
and -5/2 on the u-axis.

The method: the program computes the angles of the three triangles from the tangents of the sides. For (c) it
computes the area of the half-plane triangle by the midpoint rule for the integral of 1/v^2 and checks that the
angle sum is pi minus the area, with the values 164.88 degrees and 0.26394 of the text.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera


def unit(w):
    return w / np.linalg.norm(w)


def ball(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def tube(u, v):
    return np.array([math.cos(u), math.sin(u), v])


def psi(s):
    return math.acosh(max(1.0, math.exp(s))) - math.sqrt(max(0.0, 1 - math.exp(-2 * s)))


def phi(u, v):
    return np.array([math.cos(u) / v, math.sin(u) / v, psi(math.log(v))])


def angle(t, s):
    return math.degrees(math.acos(t @ s / (np.linalg.norm(t) * np.linalg.norm(s))))


# (a) the sphere
NP, E0, E70 = np.array([0.0, 0, 1]), ball(0, 0), ball(math.radians(70), 0)


def tang(A, B):
    return B - (A @ B) * A


SA = [angle(tang(NP, E0), tang(NP, E70)), angle(tang(E0, NP), tang(E0, E70)), angle(tang(E70, NP), tang(E70, E0))]
assert np.allclose(SA, [70, 90, 90])


def cap(u, v):
    p = (1 - u) * NP + u * ((1 - v) * E0 + v * E70)
    return 1.004 * p / np.linalg.norm(p)


# (b) the cylinder: the chart is an isometry, so the angles are those of the plane triangle
PA, PB, PC = np.array([0.0, 0]), np.array([2.0, 0]), np.array([1.0, 1.5])
CA = [angle(PB - PA, PC - PA), angle(PA - PB, PC - PB), angle(PA - PC, PB - PC)]
assert abs(sum(CA) - 180) < 1e-9


def flat(u, v):
    p = (1 - u) * PA + u * ((1 - v) * PB + v * PC)
    return 1.004 * tube(p[0], 0) * np.array([1, 1, 0]) + np.array([0, 0, p[1]])


# (c) the pseudosphere
C1, C2 = 25 / 12, -5 / 2
R1, R2 = math.hypot(C1, 1.5), math.hypot(C2, 4.0)


def low(u):
    return math.sqrt(R1 * R1 - (u - C1) ** 2)


def high(u):
    return math.sqrt(R2 * R2 - (u - C2) ** 2)


def circle_tangent(c, p, toward):
    t = np.array([-(p[1]), p[0] - c])          # perpendicular to the radius from (c, 0)
    return t if t @ (toward - p) > 0 else -t


HA, HB, HC = np.array([0.0, 1.5]), np.array([0.0, 4.0]), np.array([1.5, 2.5])
up = np.array([0.0, 1.0])
HANG = [angle(up, circle_tangent(C1, HA, HC)), angle(-up, circle_tangent(C2, HB, HC)),
        angle(circle_tangent(C1, HC, HA), circle_tangent(C2, HC, HB))]
n = 2000
us = (np.arange(n) + 0.5) * 1.5 / n
AREA = sum(1 / low(u) - 1 / high(u) for u in us) * 1.5 / n
assert abs(sum(HANG) - 164.88) < 0.01 and abs(AREA - 0.26394) < 1e-5
assert abs(math.radians(sum(HANG)) - (math.pi - AREA)) < 1e-6


def hyp(s, t):
    u = 1.5 * s
    return phi(u, low(u) + t * (high(u) - low(u))) * np.array([1.01, 1.01, 1])


def shaded(ax, sheet, patch, sides, verts, n0=12):
    s = Scene(ax)
    s.surface(sheet, color="muted", edge="muted", width=0.03, k=(0.55, 0.92))
    m = len(s.items)
    s.surface(grid(patch, 0, 1, 0, 1, n0, n0), color="accent", edge="accent", width=0.02, k=(0.35, 0.7))
    s.items[m:] = [(d + 0.08, kind, data) for d, kind, data in s.items[m:]]   # the patch lies on the sheet
    for side in sides:
        s.curve(side, bias=0.12, color="ink", width=1.0)
    for p in verts:
        s.dot(p, r=0.03, bias=0.2)
    s.draw()


ALT = ("Three panels. Left: a sphere with a triangle that has one corner at the north pole and two on the equator. "
       "Middle: an upright cylinder with a triangle whose base runs along a circle and whose two other sides "
       "climb as parts of helices. Right: a pseudosphere, a trumpet-shaped surface, with a thin curved triangle on "
       "its side.")


@figure("g3-lgb-triangles", size=(FULL, 2.2), panels=3, share=False, view=(20, 22), alt=ALT)
def triangles(a, b, c):
    ts = np.linspace(0, 1, 41)
    sides = [[unit((1 - t) * P + t * Q) * 1.006 for t in ts] for P, Q in [(NP, E0), (E0, E70), (E70, NP)]]
    shaded(a, grid(ball, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18), cap, sides, [NP, E0, E70])

    b.camera = Camera(60, 18)
    lift = lambda p: np.array([1.006 * math.cos(p[0]), 1.006 * math.sin(p[0]), p[1]])
    sides = [[lift((1 - t) * P + t * Q) for t in ts] for P, Q in [(PA, PB), (PB, PC), (PC, PA)]]
    shaded(b, grid(tube, 0, 2 * math.pi, -0.4, 1.9, 36, 10), flat, sides, [lift(PA), lift(PB), lift(PC)])

    c.camera = Camera(40, 12)
    sheet = grid(phi, 0, 2 * math.pi, 1.0, 6.0, 36, 24)
    sides = [[phi(0, 1.5 + 2.5 * t) * np.array([1.01, 1.01, 1]) for t in ts],
             [phi(1.5 * t, low(1.5 * t)) * np.array([1.01, 1.01, 1]) for t in ts],
             [phi(1.5 * t, high(1.5 * t)) * np.array([1.01, 1.01, 1]) for t in ts]]
    shaded(c, sheet, hyp, sides, [phi(0, 1.5), phi(0, 4), phi(1.5, 2.5)])
