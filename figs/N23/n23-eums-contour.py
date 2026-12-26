"""N23, Chapter 2, fig:eums-contour. The contour in the proof of the trapezoidal rule on the line.

The function f is holomorphic in the strip |Im z| < a, whose edges are dashed. The rectangle has its horizontal sides on
Im z = b and Im z = -b with b < a, and its vertical sides at -(n + 1/2)h and (n + 1/2)h with n = 3, h = 1. The dots are
the nodes kh, the poles of 1/(e^(2 pi i z/h) - 1). The program checks that the denominator is 0 at the nodes and that
its absolute value on the vertical sides is at least 1.
"""

import cmath
import math

from mhb.figlib import FULL, figure

A, BB, N = 1.15, 0.8, 3
X = N + 0.5


def den(z):
    return cmath.exp(2j * math.pi * z) - 1


assert all(abs(den(k)) < 1e-12 for k in range(-N, N + 1)) and BB < A
assert all(abs(den(complex(s * X, BB * i / 50))) >= 1 for s in (-1, 1) for i in range(-50, 51))

ALT = ("The real axis with dots at the nodes. Two dashed horizontal lines are at the heights a and -a. Between them "
       "a rectangle with arrows against the clock has its horizontal sides at the heights b and -b. It contains seven "
       "nodes, and each vertical side crosses the axis in the middle between two nodes.")


@figure("n23-eums-contour", size=(FULL * 0.86, 1.9), aspect="auto", alt=ALT)
def contour(c):
    c.view(-5.2, 5.6, -1.5, 1.6)
    c.arrow((-5.1, 0), (5.1, 0), color="muted", width=0.6)
    c.label((5.1, 0), r"\operatorname{Re} z", pos="above", size="scriptsize", gap=4)
    for s, name in ((1, "a"), (-1, "-a")):
        c.segment((-5.0, s * A), (4.9, s * A), color="muted", width=0.8, dash="dashed")
        c.label((4.9, s * A), rf"\operatorname{{Im}} z = {name}", pos="above left", size="scriptsize", gap=2)
    corners = [(-X, -BB), (X, -BB), (X, BB), (-X, BB)]
    for p, q in zip(corners, corners[1:] + corners[:1]):
        c.segment(p, q, color="accent", width=1.2)
    for p, q in (((0.3, -BB), (0.75, -BB)), ((0.75, BB), (0.3, BB)), ((X, 0.3), (X, 0.52)), ((-X, -0.3), (-X, -0.52))):
        c.arrow(p, q, color="accent", width=1.2)
    c.points([(k, 0) for k in range(-4, 5)], r=1.5)
    for k, name in ((-1, "-h"), (0, "0"), (1, "h"), (2, "2h"), (3, "3h")):
        c.label((k, 0), name, pos="below", size="scriptsize", gap=4)
    c.label((-X / 2, BB), "ib", pos="below", size="scriptsize", color="accent", gap=3)
    c.label((-X / 2, -BB), "-ib", pos="above", size="scriptsize", color="accent", gap=3)
