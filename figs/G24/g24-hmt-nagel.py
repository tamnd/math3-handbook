"""G24, Chapter 6, fig:hmt-nagel: the diameter of the incircle through D, and the Nagel line.

(a) A triangle with b != c. The program computes the incircle, its diameter DD*, and the excircle opposite A with its
touch point D' on BC. It asserts that A, D*, D' are collinear with D* between A and D', that the homothety with the
centre A and the factor s/(s - a) takes the incircle to the excircle, and that M_a - I = (D' - D*)/2. (b) A second
triangle with the lines AD', BE', CF'. The program asserts that they meet at one point N_a and that
N_a - G = -2(I - G).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (centroid, dist, excircle, incircle, line_meet, midpoint, orient, touch_points,  # noqa: E402
                    triangle_from_sides)

from mhb.figlib import figure  # noqa: E402



def diameter_parts(a, b, c):
    """The incircle, its diameter DD*, the excircle opposite A and its touch point D', with the asserts of (a)."""
    A, B, C = triangle_from_sides(a, b, c)
    s = (a + b + c) / 2
    I, r = incircle(A, B, C)
    Ia, ra = excircle(A, B, C)
    D = touch_points(I, A, B, C)[0]
    Ds = 2 * I - D
    Dp = touch_points(Ia, A, B, C)[0]
    Ma = midpoint(B, C)
    k = s / (s - a)
    assert np.allclose(A + k * (I - A), Ia) and np.isclose(k * r, ra)
    assert np.allclose(A + k * (Ds - A), Dp)
    assert np.allclose(Ma - I, (Dp - Ds) / 2)
    return A, B, C, I, r, Ia, ra, D, Ds, Dp, Ma


PA = diameter_parts(3.6, 4.7, 3.4)
A, B, C, I, r, Ia, ra, D, Ds, Dp, Ma = diameter_parts(3.2, 4.4, 3.6)
Ep = touch_points(excircle(B, C, A)[0], A, B, C)[1]
Fp = touch_points(excircle(C, A, B)[0], A, B, C)[2]
Na = line_meet(A, Dp, B, Ep)
assert abs(orient(C, Fp, Na)) < 1e-9
G = centroid(A, B, C)
assert np.allclose(Na - G, -2 * (I - G))
w = (Na - I) / dist(I, Na)

ALT = ("Two panels, each with a triangle ABC, B and C on a horizontal base. (a) The incircle with the centre I touches "
       "BC at D; the diameter through D ends at D* at the top of the incircle. The excircle opposite A lies below "
       "BC and touches it at D'. A line from A passes through D* and D'. A dashed line through I and the midpoint "
       "M_a of BC is parallel to it. (b) Thin lines join A to D', B to E' on CA and C to F' on AB; they meet at the "
       "Nagel point N_a. A dashed line passes through I, G and N_a, with G between them and nearer to I.")


def draw_diameter(p, A, B, C, I, r, Ia, ra, D, Ds, Dp, Ma):
    p.polygon([A, B, C], color="ink", width=1.0)
    p.segment(B, B + 1.25 * (B - A), color="muted", width=0.5)
    p.segment(C, C + 1.0 * (C - A), color="muted", width=0.5)
    p.circle(I, r, color="ink", width=0.8)
    p.circle(Ia, ra, color="accent", width=0.8)
    p.segment(D, Ds, color="muted", width=0.6)
    p.segment(A, Dp, color="accent", width=0.8)
    v = (Dp - Ds) / dist(Dp, Ds)
    p.segment(I - 0.5 * v, Ma + 0.08 * v, color="muted", width=0.6, dash="dashed")
    p.point(A, "A", pos=90)
    p.point(B, "B", pos=150)
    p.point(C, "C", pos=30)
    p.point(I, "I", pos=180)
    p.point(D, "D", pos=-150)
    p.point(Ds, "D^*", pos=150, gap=4.5)
    p.point(Dp, "D'", pos=-60)
    p.point(Ma, "M_a", pos=-90)
    p.caption = "the diameter $DD^*$"


@figure("g24-hmt-nagel", size=(5.2, 3.4), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def nagel(p, q):
    draw_diameter(p, *PA)
    q.polygon([A, B, C], color="ink", width=1.0)
    for X, Y in ((A, Dp), (B, Ep), (C, Fp)):
        q.segment(X, Y, color="muted", width=0.6)
    q.segment(I - 0.5 * w, Na + 0.5 * w, color="accent", width=0.8, dash="dashed")
    q.point(A, "A", pos=90)
    q.point(B, "B", pos=210)
    q.point(C, "C", pos=-30)
    q.point(Dp, "D'", pos=-90)
    q.point(Ep, "E'", pos=30)
    q.point(Fp, "F'", pos=150)
    q.point(I, "I", pos=-30)
    q.point(G, "G", pos=0)
    q.point(Na, "N_a", pos=0)
    q.caption = "the Nagel line"
