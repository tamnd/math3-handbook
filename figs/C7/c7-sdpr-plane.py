"""C7, Chapter 11, fig:sdpr-plane. A random plane between two unit vectors, and the view in the plane of the vectors.

The program checks the signs of the inner products in panel (a), and in panel (b) that the signs differ exactly for the
directions in the two marked arcs, which have the length of the angle."""

import math

import numpy as np
from mhb.figlib import WIDE, figure
from mhb.figlib.geom import plane_patch


def unit(v):
    return np.array(v, float) / np.linalg.norm(v)


G, U, V = unit((0.2, -0.15, 1)), unit((0.95, -0.2, 0.55)), unit((0.55, 0.75, -0.62))
assert G @ U > 0.3 and G @ V < -0.3
A, B, PHI = 15, 85, 135
THETA = B - A
ARCS = [(A + 90, B + 90), (A - 90, B - 90)]


def s(x):
    return math.cos(math.radians(x)) > 0


for x in range(-180, 180):
    x += 0.5
    inside = any(lo < y < hi for lo, hi in ARCS for y in (x, x + 360, x - 360))
    assert (s(x - A) != s(x - B)) == inside
assert all(hi - lo == THETA for lo, hi in ARCS) and ARCS[0][0] < PHI < ARCS[0][1]


def at(deg, r=1.0):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


ALT = ("Two panels. (a) A shaded plane in space through the common start of three arrows. The arrow g stands upright on "
       "the plane. The arrow u is above the plane and the arrow v is below it. (b) A circle with two arrows u and v that "
       "have the angle theta. Two opposite arcs of the circle are drawn thick, and each one has the length theta. A third "
       "arrow, the projection of g, points into one of the thick arcs, and its angle phi is measured from the horizontal "
       "axis.")


@figure("c7-sdpr-plane", size=(WIDE, 2.4), panels=2, share=False, view=(-60, 16), alt=ALT)
def plane(a, b):
    a.polygon3(plane_patch(G, 0, (0, 0, 0), 1.05), fill="series3", k=0.75, opacity=0.7, edge="muted")
    a.arrow3((0, 0, 0), tuple(G), color="ink", width=1.1, label="g", pos="above")
    a.arrow3((0, 0, 0), tuple(U), color="series1", width=1.2, label="u", pos="right")
    a.arrow3((0, 0, 0), tuple(V), color="series2", width=1.2, label="v", pos="right")
    b.view(-1.35, 1.35, -1.25, 1.25)
    b.circle((0, 0), 1, color="muted", width=0.5)
    b.segment((-1.25, 0), (1.25, 0), color="light", width=0.5)
    for lo, hi in ARCS:
        b.arc((0, 0), 1, lo, hi, color="ink", width=2.6)
        b.label(at((lo + hi) / 2, 1.08), r"\theta", pos="left" if lo > 0 else "right", gap=1)
    b.arrow((0, 0), at(A), color="series1", width=1.2)
    b.arrow((0, 0), at(B), color="series2", width=1.2)
    b.label(at(A, 1.05), "u", pos="right")
    b.label(at(B, 1.05), "v", pos="above")
    b.arrow((0, 0), at(PHI, 0.93), color="ink", width=1.1)
    b.label(at(PHI, 0.6), "g", pos="left", gap=3)
    b.arc((0, 0), 0.5, A, B, color="ink", width=0.5)
    b.label(at((A + B) / 2, 0.52), r"\theta", pos="above right", gap=1)
    b.arc((0, 0), 0.24, 0, PHI, color="ink", width=0.5)
    b.label(at(100, 0.25), r"\varphi", pos="above", gap=1)
