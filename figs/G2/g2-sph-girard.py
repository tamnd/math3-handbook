"""G2, Chapter 7, fig:sph-girard. The three great circles of a triangle, and the lune at A.

The great circles of the sides of T = ABC cut the sphere into eight triangles. The lune at A between the great
circles AB and AC holds T and the triangle T_A with the corners B, C and -A, on the other side of BC. The figure shades
T and the visible part of that lune; T_B and T_C are the triangles of the lunes at B and at C. The program checks
that the labels of T_A, T_B and T_C lie in their triangles.
"""

import numpy as np

from mhb.figlib import figure
from sphkit import View, circle, slerp, sph, unit

A, B, C = sph(12, 5), sph(8, 62), sph(58, 32)
V = View(30, 33)
nAB, nAC, nBC = unit(np.cross(A, B)), unit(np.cross(A, C)), unit(np.cross(B, C))


def inside(x, P, Q, R):
    """x lies in the triangle PQR when it is on the side of each side's great circle that holds the third corner."""
    return all(np.sign(x @ np.cross(u, v)) == np.sign(w @ np.cross(u, v)) for u, v, w in ((P, Q, R), (Q, R, P),
                                                                                            (R, P, Q)))


TA, TB, TC = unit(B + C - 0.45 * A), unit(C + A - 0.45 * B), unit(A + B - 0.45 * C)
assert inside(TA, -A, B, C) and inside(TB, A, -B, C) and inside(TC, A, B, -C)
assert all(V.front(p) for p in (TA, TB, TC))


def half(P, Q):
    """The half great circle from P through Q to -P."""
    n = unit(np.cross(P, Q))
    w = np.cross(n, P)
    return [np.cos(t) * P + np.sin(t) * w for t in np.linspace(0, np.pi, 200)]


def lune_front(P, Q, R):
    """The boundary of the visible part of the lune at P between the half circles toward Q and toward R."""
    h1 = [p for p in half(P, Q) if V.front(p)]
    h2 = [p for p in half(P, R) if V.front(p)]
    a1 = np.arctan2(*V.P(h1[-1])[::-1])
    a2 = np.arctan2(*V.P(h2[-1])[::-1])
    mid = V.P(unit(Q + R))
    am = np.arctan2(mid[1], mid[0])
    if a2 < a1:
        a1, a2, h1, h2 = a2, a1, h2, h1
    ts = np.linspace(a1, a2, 60) if a1 <= am <= a2 else np.linspace(a2, a1 + 2 * np.pi, 60)
    rim = [V.right * np.cos(t) + V.up * np.sin(t) for t in ts]
    if not (a1 <= am <= a2):
        h1, h2 = h2, h1
    return h1 + rim + h2[::-1]


ALT = ("A sphere with three great circles that form a triangle T with corners A, B and C. T is shaded dark. The "
       "lune at A, which runs from A through T and across the side BC toward the hidden point minus A, is shaded "
       "light. The neighbouring triangles T A, T B and T C across the three sides of T are labelled.")


@figure("g2-sph-girard", size=(2.6, 2.6), alt=ALT)
def girard(c):
    V.outline(c)
    V.region(c, lune_front(A, B, C), k=0.88)
    t = slerp(A, B) + slerp(B, C)[1:] + slerp(C, A)[1:]
    V.region(c, t, k=0.6)
    for n in (nAB, nAC, nBC):
        V.curve(c, circle(n), color="ink", width=0.8)
    V.point(c, A, "A", pos="below left", halo=True)
    V.point(c, B, "B", pos="below right", halo=True)
    V.point(c, C, "C", pos="above")
    c.label(V.P(unit(A + B + C)), "T")
    c.label(V.P(TA), "T_A")
    c.label(V.P(TB), "T_B")
    c.label(V.P(TC), "T_C")
