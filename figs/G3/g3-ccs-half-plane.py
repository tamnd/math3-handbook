"""G3, Chapter 12, fig:ccs-half-plane.

Left: the geodesics of the half-plane H through (0, 1) in the directions alpha = 0, 15, ..., 165 degrees: the vertical
line u = 0 for alpha = 90 degrees and otherwise the half-circle with centre (tan alpha, 0) and radius sec alpha.
Right: the geodesic triangle with the vertices A = (1.4, 0.5), B = (3.7, 0.8), C = (2.4, 2.5), and the region
|u| < 1, v > sqrt(1 - u^2), cut off at v = 3.

The method: the program checks that each half-circle passes through (0, 1) with the tangent direction alpha. For the
triangle it finds each side as the arc of the half-circle through two vertices, the angles from the tangents of the
arcs, and the area as the integral of du / v around the boundary (Green's formula for the area element du dv / v^2).
It checks that the area is pi minus the angle sum, as in thm:ccs-hyperbolic-triangle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

UMAX, VTOP = 3.9, 3.0
ALPHAS = [math.radians(15 * k) for k in range(12)]


def geodesic_through(alpha):
    """The points of the geodesic through (0, 1) with the direction alpha, inside the window."""
    if abs(alpha - math.pi / 2) < 1e-12:
        return [(0.0, v) for v in np.linspace(0, VTOP, 2)]
    c, r = math.tan(alpha), 1 / abs(math.cos(alpha))
    return [(c + r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, math.pi, 721)]


for al in ALPHAS:
    if abs(al - math.pi / 2) < 1e-12:
        continue
    c, r = math.tan(al), 1 / abs(math.cos(al))
    p = np.array([0.0, 1.0])
    assert abs(np.linalg.norm(p - (c, 0)) - r) < 1e-12
    rad = p - (c, 0)
    assert abs(rad @ (math.cos(al), math.sin(al))) < 1e-12


def side(p, q, n=400):
    """The geodesic arc from p to q as a list of points."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    if abs(p[0] - q[0]) < 1e-12:
        return [p + t * (q - p) for t in np.linspace(0, 1, n)]
    c = (q @ q - p @ p) / (2 * (q[0] - p[0]))
    r = math.hypot(p[0] - c, p[1])
    t0, t1 = math.atan2(p[1], p[0] - c), math.atan2(q[1], q[0] - c)
    return [np.array([c + r * math.cos(t), r * math.sin(t)]) for t in np.linspace(t0, t1, n)]


A, B, C = (1.4, 0.5), (3.7, 0.8), (2.4, 2.5)
SIDES = [side(A, B), side(B, C), side(C, A)]


def angle(p, q1, q2):
    s1, s2 = side(p, q1, 200001), side(p, q2, 200001)
    d1, d2 = s1[1] - s1[0], s2[1] - s2[0]
    return math.acos(d1 @ d2 / np.linalg.norm(d1) / np.linalg.norm(d2))


ANG = [angle(A, B, C), angle(B, C, A), angle(C, A, B)]
BOUND = np.array([p for s in SIDES for p in s[:-1]])
nx = np.roll(BOUND, -1, axis=0)
AREA = float(((nx[:, 0] - BOUND[:, 0]) * 2 / (nx[:, 1] + BOUND[:, 1])).sum())
AREA = abs(AREA)
assert abs(AREA - (math.pi - sum(ANG))) < 1e-4, AREA
assert 0.1 < AREA < 2
IDEAL = ([(-1.0, VTOP)] + [(math.cos(t), math.sin(t)) for t in np.linspace(math.pi, 0, 121)] + [(1.0, VTOP)])
ALT = ("Two panels of the upper half-plane above a horizontal axis. Left: twelve curves through one point at height 1 "
       "above the origin, a vertical line and eleven half-circles of different sizes whose centres lie on the axis. "
       "Right: a small triangle whose sides are arcs of half-circles, with its three angles marked, and a shaded region "
       "above a half-circle of radius 1 between two vertical lines.")


@figure("g3-ccs-half-plane", size=(FULL, 2.0), panels=2, share=True, alt=ALT)
def half_plane(a, b):
    for ax in (a, b):
        ax.view(-UMAX, UMAX, -0.25, VTOP)
        ax.path([(-UMAX, 0), (UMAX, 0)], color="ink", width=0.5)
        ax.label((UMAX, 0), "u", pos="below left", size="footnotesize")
    for al in ALPHAS:
        a.path(geodesic_through(al), color="accent", width=0.6)
    a.point((0, 1), r=1.6)
    b.region(IDEAL, color="accent", k=0.8)
    b.path(IDEAL, color="accent", width=0.6)
    b.path([(-1, 0), (-1, 1e-9)], color="accent", width=0.6)
    b.path([(math.cos(t), math.sin(t)) for t in np.linspace(0, math.pi, 121)], color="muted", width=0.4,
           dash="dashed")
    for x in (-1, 1):
        b.path([(x, 0), (x, VTOP)], color="muted", width=0.4, dash="dashed")
    b.label((0, 2.0), r"\pi", size="footnotesize")
    b.region(BOUND, color="muted", k=0.75)
    for s in SIDES:
        b.path(s, color="ink", width=0.8)
    for p, q1, q2, lab in ((A, B, C, r"\alpha"), (B, C, A, r"\beta"), (C, A, B, r"\gamma")):
        s1, s2 = side(p, q1), side(p, q2)
        d1, d2 = s1[1] - s1[0], s2[1] - s2[0]
        if d1[0] * d2[1] - d1[1] * d2[0] < 0:
            s1, s2 = s2, s1
        if lab == r"\gamma":
            b.angle(p, s1[40], s2[40], label=lab, r=9)
            continue
        # alpha and beta are thin cusps: the label goes outside the vertex, opposite the bisector of the two sides
        b.angle(p, s1[40], s2[40], r=9)
        u = d1 / np.linalg.norm(d1) + d2 / np.linalg.norm(d2)
        b.label(p, lab, pos=math.degrees(math.atan2(-u[1], -u[0])))
