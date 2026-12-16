"""G3, Chapter 2, fig:gpc-piecewise.

A curvilinear triangle run counterclockwise: the segment from A = (-1, 0) to B = (1, 0), an arc of radius 2 from B to
C = (0, 1.6) that bulges outward, and the mirror arc from C back to A. At each corner the arrows give the incoming
unit tangent T^- and the outgoing T^+, and an arc marks the exterior angle epsilon_i from T^- to T^+.

The method: the program computes the centres of the arcs, the tangents at their ends and the exterior angles in
(-pi, pi), and checks that the turning along the two arcs plus the three exterior angles is 2 pi
(eq:gpc-hopf-piecewise).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A, B, C = np.array([-1.0, 0]), np.array([1.0, 0]), np.array([0, 1.6])
R = 2.0


def centre(p, q):
    """The centre of the circle of radius R through p and q on the left of the chord from q to p, so that the arc
    from p to q run counterclockwise bulges to the right of the chord, outward."""
    m, d = (p + q) / 2, q - p
    n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    return m + n * math.sqrt(R * R - (d @ d) / 4)


def arc(p, q):
    c = centre(p, q)
    a0, a1 = (math.atan2(*(x - c)[::-1]) for x in (p, q))
    if a1 < a0:
        a1 += 2 * math.pi
    return c, a0, a1


ARCS = [arc(B, C), arc(C, A)]
for c, a0, a1 in ARCS:
    assert a1 - a0 < math.pi


def tangent_ccw(c, a):
    return np.array([-math.sin(a), math.cos(a)])


T_seg = (B - A) / np.linalg.norm(B - A)
(c1, a10, a11), (c2, a20, a21) = ARCS
CORNERS = [  # point, T-, T+
    (B, T_seg, tangent_ccw(c1, a10)),
    (C, tangent_ccw(c1, a11), tangent_ccw(c2, a20)),
    (A, tangent_ccw(c2, a21), T_seg),
]


def ext(u, v):
    return math.atan2(u[0] * v[1] - u[1] * v[0], u @ v)


EPS = [ext(u, v) for _, u, v in CORNERS]
assert all(0 < e < math.pi for e in EPS)
assert abs((a11 - a10) + (a21 - a20) + sum(EPS) - 2 * math.pi) < 1e-12
ALT = ("A rounded triangle with a straight base and two outward curved sides meeting at a top corner. At each of "
       "the three corners two arrows leave the corner: one continues the side that arrives, the other follows the "
       "side that leaves, and a small arc between them marks the exterior angle, labelled epsilon 1, 2 and 3.")


@figure("g3-gpc-piecewise", size=(FULL * 0.7, 2.6), alt=ALT)
def piecewise(ax):
    ax.segment(A, B, color="ink", width=1.2)
    for c, a0, a1 in ARCS:
        ax.arc(c, R, math.degrees(a0), math.degrees(a1), color="ink", width=1.2)
    for i, (p, u, v) in enumerate(CORNERS):
        ax.arrow(p, p + 0.6 * u, color="muted", width=0.8, label=r"\mathbf{T}^-" if i == 0 else None, pos="below")
        ax.arrow(p, p + 0.6 * v, color="accent", width=0.9, label=r"\mathbf{T}^+" if i == 0 else None, pos="right")
        ax.angle(p, p + u, p + v, label=rf"\varepsilon_{i + 1}", r=14)
        ax.point(p, r=1.3)
    ax.arrow((-0.1, 0), (0.15, 0), color="ink", width=1.2)
