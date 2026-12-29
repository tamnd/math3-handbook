"""G24, Chapter 2, fig:cyq-imo2022: the figure of IMO 2022, Problem 4.

A convex pentagon ABCDE with |BC| = |DE| and a point T inside with |TB| = |TD|, |TC| = |TE| and
angle ABT = angle TEA. The program builds the pentagon from a rotation about T, then asserts the hypotheses,
the order of the points on the lines AB and AE, that T is between C and Q and between D and S, and that
P, S, Q, R and C, D, Q, S lie on circles.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, circle_through, dist, equal_angles, equal_lengths, line_meet, orient, pt,  # noqa: E402
                    rotate)

from mhb.figlib import figure  # noqa: E402


def point_out(cv, P, name, centre, **kw):
    """A dot at P with its label on the side away from the centre."""
    cv.point(P, name, pos=math.degrees(math.atan2(P[1] - centre[1], P[0] - centre[0])), **kw)


def e(deg):
    return pt(math.cos(math.radians(deg)), math.sin(math.radians(deg)))


def between(X, P, Q):
    """X is strictly between P and Q on one line."""
    t = float((X - P) @ (Q - P)) / float((Q - P) @ (Q - P))
    return 0 < t < 1 and abs(orient(P, Q, X)) < 1e-9 * (1 + dist(P, Q) ** 2)


T = pt(0.0, 0.0)
p, q, b, g, th, al = 2.594, 2.921, 189.39, 305.05, 146.10, 79.70
B0, C0 = p * e(b), q * e(g)
D0, E0 = rotate(B0, T, th), rotate(C0, T, th)
A0 = line_meet(B0, B0 + rotate(T - B0, pt(0, 0), -al), E0, E0 + rotate(T - E0, pt(0, 0), al))
turn = 90.0 - math.degrees(math.atan2(A0[1], A0[0]))
A, B, C, D, E = (rotate(X, T, turn) / 2.2 for X in (A0, B0, C0, D0, E0))
poly = [A, B, C, D, E]
assert all(orient(poly[i], poly[(i + 1) % 5], poly[(i + 2) % 5]) > 0 for i in range(5))
assert all(orient(poly[i], poly[(i + 1) % 5], T) > 0 for i in range(5))
assert np.isclose(dist(B, C), dist(D, E)) and np.isclose(dist(T, B), dist(T, D)) and np.isclose(dist(T, C), dist(T, E))
assert np.isclose(angle(A, B, T), angle(T, E, A))
P, Q = line_meet(A, B, C, D), line_meet(A, B, C, T)
R, S = line_meet(A, E, C, D), line_meet(A, E, D, T)
assert between(B, P, A) and between(A, B, Q) and between(E, R, A) and between(A, E, S)
assert between(T, C, Q) and between(T, D, S)
W1, W2 = circle_through(P, Q, R), circle_through(C, D, Q)
assert np.isclose(dist(S, W1[0]), W1[1]) and np.isclose(dist(S, W2[0]), W2[1])

ALT = ("A convex pentagon ABCDE with a point T inside. Equal tick marks show |BC| = |DE|, |TB| = |TD| and "
       "|TC| = |TE|, and equal arcs mark the angles ABT and TEA. The line AB meets the line CD at P and the line CT "
       "at Q beyond A; the line AE meets CD at R and DT at S beyond A. One circle passes through P, S, Q, R, and a "
       "dashed circle passes through C, D, Q, S.")


@figure("g24-cyq-imo2022", size=(3.6, 3.6), alt=ALT)
def imo2022(c):
    c.circle(*W1, color="series1", width=0.9)
    c.circle(*W2, color="series2", width=0.8, dash="dashed")
    c.segment(P, Q, color="ink", width=0.7)
    c.segment(R, S, color="ink", width=0.7)
    c.segment(P, R, color="ink", width=0.7)
    c.polygon(poly, color="ink", width=1.1)
    c.segment(C, Q, color="muted", width=0.8)
    c.segment(D, S, color="muted", width=0.8)
    c.segment(T, B, color="muted", width=0.8)
    c.segment(T, E, color="muted", width=0.8)
    equal_lengths(c, [(B, C), (D, E)], n=1)
    equal_lengths(c, [(T, B), (T, D)], n=2)
    equal_lengths(c, [(T, C), (T, E)], n=3)
    equal_angles(c, [(B, A, T), (E, T, A)], n=1, r=10.0)
    ctr = (A + B + C + D + E) / 5
    for X, n in zip(poly + [P, Q, R, S], "ABCDEPQRS"):
        if n == "A":
            c.point(X, n, pos=0)
        else:
            point_out(c, X, n, ctr)
    c.point(T, "T", pos=0)
