"""N2, Chapter 13, fig:green-planimeter.

A linear planimeter with an arm of length L = 4. The elbow E slides on the rail y = 0, and the tracer T is on the
ellipse with centre (3, 0.5) and half axes 2 and 1, at the parameter t = 1. The wheel at T rolls by the motion of T
along the unit normal n of the arm.

The method: the program checks that |T - E| = L, that the normal n is a unit vector at a right angle to the arm, and
that the roll field (-y/L, sqrt(L^2 - y^2)/L) has scalar curl 1/L at sample points, by central differences.
"""

import math

import numpy as np

from mhb.figlib import figure

L = 4.0
CX, CY, AX, BY = 3.0, 0.5, 2.0, 1.0
T0 = 1.0
T = np.array([CX + AX * math.cos(T0), CY + BY * math.sin(T0)])
E = np.array([T[0] - math.sqrt(L * L - T[1] ** 2), 0.0])
U = (T - E) / L
N = np.array([-U[1], U[0]])
assert abs(np.linalg.norm(T - E) - L) < 1e-12 and abs(np.linalg.norm(N) - 1) < 1e-12 and abs(N @ U) < 1e-12


def roll(x, y):
    return (-y / L, math.sqrt(L * L - y * y) / L)


h = 1e-5
for x, y in ((1.0, 0.3), (2.5, -1.2), (4.0, 2.0)):
    qx = (roll(x + h, y)[1] - roll(x - h, y)[1]) / (2 * h)
    py = (roll(x, y + h)[0] - roll(x, y - h)[0]) / (2 * h)
    assert abs(qx - py - 1 / L) < 1e-8
S = np.linspace(0, 2 * math.pi, 145)
ELLIPSE = [(CX + AX * math.cos(s), CY + BY * math.sin(s)) for s in S]
ALT = ("A horizontal rail runs across the lower part of a shaded ellipse. A point E slides on the rail, and a "
       "straight arm of length L goes from E up and to the right to a point T on the boundary of the ellipse. At T a "
       "short thick bar shows the wheel, and an arrow n at a right angle to the arm shows the direction in which the "
       "wheel rolls. An arrow on the ellipse shows that T goes around it counterclockwise.")


@figure("n2-planimeter", size=(3.6, 2.0), alt=ALT)
def planimeter(c):
    c.segment((-1.0, 0), (6.0, 0), color="muted", width=2.4)
    c.label((5.6, 0), r"\text{rail}", pos="below", size="small", color="muted")
    c.region(ELLIPSE, color="accent", k=0.88)
    c.curve(ELLIPSE, closed=True)
    c.arrow((CX + AX * math.cos(2.6), CY + BY * math.sin(2.6)), (CX + AX * math.cos(2.7), CY + BY * math.sin(2.7)),
            color="accent", width=1.2)
    c.segment(E, T, color="ink", width=1.2)
    c.label((E + T) / 2, "L", pos="above left")
    c.segment(T - 0.22 * N, T + 0.22 * N, color="ink", width=3.0)
    c.arrow(T, T + 0.9 * N, color="ink", width=0.9, label=r"\mathbf{n}", pos="above")
    c.point(E, "E", pos="below")
    c.point(T)
    c.label(T, "T", pos="above right", gap=6)
