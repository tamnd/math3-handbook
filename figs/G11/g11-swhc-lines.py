"""G11, Chapter 2, fig:swhc-lines. A bundle of rank 2, the plane over one point, and the circle of its lines.

(a) The base B is a segment and b a point of it. The plane E_b is drawn as the parallelogram c + s U + t V with |s|, |t| <= 1 above
b. Six lines through c, at the parameters phi = k pi / 6, have the directions cos(phi) U + sin(phi) V; the line L at phi_L = pi / 3
is marked.
(b) P(E) has the circle P(E_b) over b, drawn as a circle of radius R, and circles over two more points of B. A line at the
parameter phi is the point at the angle 2 phi, so phi and phi + pi give the same point and P(E_b) is a copy of RP^1. At the point
L a short segment stands for the fibre of the line bundle ell_E, which is L itself.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * math.pi
BX = (0.0, 3.0)               # the segment B
XB = 1.5                      # the point b
C = np.array([XB, 1.25])        # the origin of E_b, straight above b
U = np.array([0.95, 0.0])
V = np.array([0.34, 0.5])
PHI = [math.pi * k / 6 for k in range(6)]
PHI_L = PHI[2]
R = 0.42                      # the radius of a circle P(E_x) in (b)
XS = (0.3, XB, 2.7)


def ends(phi):
    """The two ends of the drawn part of the line at phi: the largest multiple of the direction inside the parallelogram."""
    c, s = math.cos(phi), math.sin(phi)
    m = 0.92 / max(abs(c), abs(s))
    assert max(abs(m * c), abs(m * s)) <= 0.92 + 1e-12
    return C - m * (c * U + s * V), C + m * (c * U + s * V)


def on_circle(x, phi):
    return np.array([x + R * math.cos(2 * phi), 1.25 + R * math.sin(2 * phi)])


for phi in PHI:
    assert np.allclose(on_circle(XB, phi), on_circle(XB, phi + math.pi))   # a line is a point of P(E_b)
assert len({tuple(np.round(on_circle(XB, p), 9)) for p in PHI}) == len(PHI)  # different lines, different points
assert abs(U[0] * V[1] - U[1] * V[0]) > 0.3                                   # U and V span the plane
ALT = ("Two panels. On the left, a horizontal segment B with a point b, and above b a slanted parallelogram, the plane E_b, with "
       "six lines through its centre. One of them, L, is in colour. On the right, the same segment B with three circles above "
       "it. The middle one, above b, is the circle P(E_b) of the lines in E_b. A point L on it is in colour, with a short "
       "segment through it labelled as the fibre of ell_E at L.")


@figure("g11-swhc-lines", size=(FULL, 2.1), panels=2, ratios=(1.0, 1.0), alt=ALT)
def lines(a, b):
    for ax in (a, b):
        ax.segment((BX[0], 0), (BX[1], 0), color="ink", width=1.1)
        ax.point((XB, 0), color="ink")
        ax.label((XB, 0), "b", pos="below", gap=4)
        ax.label((BX[1], 0), "B", pos="right", gap=4)
    corners = [C + s * U + t * V for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    a.region(corners, color="series3", edge="muted", width=0.7)
    a.helper((XB, 0.06), C)
    for phi in PHI:
        if phi != PHI_L:
            p, q = ends(phi)
            a.segment(p, q, color="muted", width=0.8)
    p, q = ends(PHI_L)
    a.segment(p, q, color="series1", width=1.3)
    a.label(q, "L", pos="above", color="series1", gap=2)
    a.point(C, color="ink", r=1.2)
    a.label(corners[1], "E_b", pos="right", gap=4)
    for x in XS:
        hot = x == XB
        b.circle((x, 1.25), R, color="series2" if hot else "muted", width=1.1 if hot else 0.8)
    b.helper((XB, 0.06), (XB, 1.25 - R))
    pl = on_circle(XB, PHI_L)
    rad = (pl - np.array([XB, 1.25])) / R
    b.segment(pl - 0.3 * rad, pl + 0.3 * rad, color="series1", width=1.3)
    b.point(pl, color="series1", r=1.8)
    b.label(pl, "L", pos="left", color="series1", gap=4)
    b.label(pl + 0.3 * rad, r"(\ell_E)_L = L", pos="above", color="series1", gap=2)
    b.label((XB + 0.04, 1.25 - R), r"P(E_b)", pos="below right", color="series2", gap=2)
