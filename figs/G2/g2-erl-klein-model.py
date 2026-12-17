"""G2, Chapter 12, fig:erl-klein-model. The Cayley-Klein distance of two points of the Klein model.

The line through P = (-0.2, 0.1) and Q = (0.5, 0.3) meets the unit circle C in A and B. With the coordinate t along
the line, P + t (Q - P), the cross ratio is (A, B; P, Q) = (p - a)(b - q) / ((b - p)(q - a)). The program checks the
numbers of the caption, 0.196 and 0.815, and checks that half the absolute logarithm of the cross ratio is the
hyperbolic distance of the points of H^2 over P and Q.
"""

import math

import numpy as np

from erlkit import chord, lift, lor
from mhb.figlib import figure

P, Q = np.array([-0.2, 0.1]), np.array([0.5, 0.3])
A, B = chord(P, Q - P)
assert abs(A @ A - 1) < 1e-12 and abs(B @ B - 1) < 1e-12
d = Q - P
a, b, p, q = ((A - P) @ d) / (d @ d), ((B - P) @ d) / (d @ d), 0.0, 1.0
assert a < p < q < b
CR = (p - a) * (b - q) / ((b - p) * (q - a))
DK = 0.5 * abs(math.log(CR))
assert round(CR, 3) == 0.196 and round(DK, 3) == 0.815
assert abs(DK - math.acosh(-lor(lift(P), lift(Q)))) < 1e-12

ALT = ("A circle C with a chord. On the chord, in order, lie the end A on the circle, the point P, the point Q and "
       "the end B on the circle. P and Q are inside the disc, left of and right of the centre.")


@figure("g2-erl-klein-model", size=(2.6, 2.6), alt=ALT)
def model(c):
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    c.label((math.cos(2.4), math.sin(2.4)), "C", pos="above left")
    c.segment(A, B, color="accent", width=1.1)
    c.point(A, "A", pos="below left")
    c.point(B, "B", pos="above right")
    c.point(P, "P", pos="above")
    c.point(Q, "Q", pos="above")
