"""G3, Chapter 9, fig:lgb-opening.

A geodesic triangle on the unit sphere with the vertices at the latitudes and longitudes (70 d, 20 d), (5 d, -25 d)
and (10 d, 60 d), where d is one degree. The sides are arcs of great circles. The angles are 92.4, 65.6 and 71.9
degrees; their sum exceeds 180 degrees by 49.9 degrees, or 0.870 radians, and this is the area of the triangle
(thm:lgb-girard).

The method: the program computes each angle from the unit tangents B - <A, B> A of the sides at the vertex A, and the
area independently by the formula tan(E/2) = |<A, B x C>| / (1 + <A, B> + <B, C> + <C, A>) of Van Oosterom and
Strackee, and checks that the two values of the excess agree.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure


def sph(lat, lon):
    a, b = math.radians(lat), math.radians(lon)
    return np.array([math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)])


def ball(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def angle(A, B, C):
    t, s = B - (A @ B) * A, C - (A @ C) * A
    return math.acos(t @ s / (np.linalg.norm(t) * np.linalg.norm(s)))


def arc(P, Q, n=40, r=1.0):
    """The shorter arc of the great circle from P to Q."""
    w = math.acos(max(-1.0, min(1.0, P @ Q)))
    return [r * (math.sin((1 - t) * w) * P + math.sin(t * w) * Q) / math.sin(w) for t in np.linspace(0, 1, n)]


V = [sph(70, 20), sph(5, -25), sph(10, 60)]
A, B, C = V
ANG = [angle(A, B, C), angle(B, C, A), angle(C, A, B)]
EXCESS = sum(ANG) - math.pi
AREA = 2 * math.atan(abs(A @ np.cross(B, C)) / (1 + A @ B + B @ C + C @ A))
assert abs(EXCESS - AREA) < 1e-12
assert [round(math.degrees(a)) for a in ANG] == [92, 66, 72] and round(math.degrees(EXCESS)) == 50


def patch(u, v):
    p = (1 - u) * A + u * ((1 - v) * B + v * C)
    return 1.004 * p / np.linalg.norm(p)


ALT = ("A sphere with a curved triangle on its front face. The three sides are arcs of great circles, continued "
       "beyond the corners as thin dashed great circles on the visible side of the sphere. The triangle is shaded, "
       "and its corners are marked A, B and C.")


@figure("g3-lgb-opening", size=(FULL * 0.6, 2.4), view=(15, 20), alt=ALT)
def opening(ax):
    s = Scene(ax)
    s.surface(grid(ball, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 48, 24), color="muted", edge="muted",
              width=0.03, k=(0.55, 0.92))
    n0 = len(s.items)
    s.surface(grid(patch, 0, 1, 0, 1, 14, 14), color="accent", edge="accent", width=0.02, k=(0.35, 0.7))
    s.items[n0:] = [(d + 0.08, kind, data) for d, kind, data in s.items[n0:]]   # the patch lies on the sphere
    for P, Q in [(A, B), (B, C), (C, A)]:
        n = np.cross(P, Q)
        n /= np.linalg.norm(n)
        e = P
        f = np.cross(n, e)
        ring = [1.002 * (math.cos(t) * e + math.sin(t) * f) for t in np.linspace(0, 2 * math.pi, 121)]
        for i in range(0, 120, 2):   # each second piece is drawn, so that the circle is dashed
            s.curve(ring[i:i + 2], bias=0.15, color="ink", width=0.4)
        s.curve(arc(P, Q, r=1.006), bias=0.2, color="ink", width=1.1)
    for P in V:
        s.dot(P, r=0.025, color="ink", bias=0.3)
    s.draw()
    for P, name, pos in [(A, "A", "above"), (B, "B", "below left"), (C, "C", "below right")]:
        ax.label(P, name, pos=pos, size="footnotesize")
