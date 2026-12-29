"""G24, Chapter 7, fig:lgt-isogonal: a point P and its isogonal conjugate P*, and the pair H, O.

(a) The program reflects the line AP in the bisector at A, and so on, and takes P* where two of the new lines meet. It
asserts that the third line passes through P*, and that the lines to P and to P* make equal angles with the sides at
each vertex. (b) For an acute triangle it asserts that the altitude from A and the line AO make equal angles with AB
and AC.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, angle_mark, circumcircle, dist, foot, line_meet, orient, orthocentre, pt,  # noqa: E402
                    reflect, right_mark)

from mhb.figlib import figure  # noqa: E402

A, B, C = pt(0.8, 1.9), pt(0.0, 0.0), pt(2.6, 0.0)
P = pt(1.7, 0.35)


def unit(v):
    return v / np.linalg.norm(v)


def mirror(V, X, Y, Q):
    """The reflection of Q in the bisector of the angle XVY."""
    return reflect(Q, V, V + unit(X - V) + unit(Y - V))


Pa, Pb, Pc = mirror(A, B, C, P), mirror(B, C, A, P), mirror(C, A, B, P)
Ps = line_meet(A, Pa, B, Pb)
assert abs(orient(C, Pc, Ps)) < 1e-9
for V, X, Y in [(A, B, C), (B, C, A), (C, A, B)]:
    assert np.isclose(angle(X, V, P), angle(Ps, V, Y))

O, R = circumcircle(A, B, C)
H = orthocentre(A, B, C)
Fa = foot(A, B, C)
assert max(angle(B, A, C), angle(A, B, C), angle(B, C, A)) < 90
assert np.isclose(angle(B, A, Fa), angle(O, A, C))
assert np.isclose(dist(O, A), R)

RADII = {1: 16, 2: 22, 3: 26}

ALT = ("Two panels. (a) A triangle ABC with a point P inside it, joined to the three vertices by black segments, and "
       "a second point P* joined to the vertices by coloured segments. At each vertex a pair of equal marks shows "
       "that the black and the coloured segment make equal angles with the two sides. (b) An acute triangle ABC in "
       "its circumcircle, with the orthocentre H on the altitude from A and the circumcentre O on the coloured "
       "segment from A. Equal marks show the angle between AB and the altitude and the angle between AO and AC.")


@figure("g24-lgt-isogonal", size=(4.8, 2.2), panels=2, alt=ALT)
def isogonal(a, b):
    a.polygon([A, B, C], color="ink", width=1.0)
    for V in (A, B, C):
        a.segment(V, P, color="ink", width=0.6)
        a.segment(V, Ps, color="accent", width=0.8)
    for n, (V, X, Y) in enumerate([(A, B, C), (B, C, A), (C, A, B)], start=1):
        U, W = (P, Ps) if angle(X, V, P) < angle(X, V, Ps) else (Ps, P)
        assert angle(X, V, U) + angle(U, V, W) + angle(W, V, Y) < 180
        assert np.isclose(angle(X, V, U), angle(W, V, Y))
        angle_mark(a, V, X, U, n=n, r=RADII[n])
        angle_mark(a, V, W, Y, n=n, r=RADII[n])
    a.point(A, "A", pos=90)
    a.point(B, "B", pos=210)
    a.point(C, "C", pos=-30)
    a.point(P, "P", pos=45)
    a.point(Ps, "P^*", pos=30)
    a.caption = "$P$ and $P^*$"
    b.circle(O, R, color="muted", width=0.6)
    b.polygon([A, B, C], color="ink", width=1.0)
    b.segment(A, Fa, color="ink", width=0.7)
    b.segment(A, O, color="accent", width=0.9)
    right_mark(b, Fa, A, C)
    angle_mark(b, A, B, Fa, r=16)
    angle_mark(b, A, O, C, r=16, color="accent")
    b.point(A, "A", pos=90)
    b.point(B, "B", pos=210)
    b.point(C, "C", pos=-30)
    b.point(H, "H", pos=180)
    b.point(O, "O", pos=0)
    b.caption = "$H$ and $O$"
