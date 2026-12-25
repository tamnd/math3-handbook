"""C8, Chapter 10, fig:larn-lattice. Two bases of one lattice, and the torus from its cell.

The program asserts that v1 = (2, 0.4), v2 = (0.6, 1.6) and v1, v1 + v2 span the same lattice (each basis is an
integer combination of the other, with determinant 1), and that both cells have the area 2.96.
"""

import math

import numpy as np
from larnkit import Torus, circle_profile

from mhb.figlib import figure, style

V1, V2 = np.array([2, 0.4]), np.array([0.6, 1.6])
W = V1 + V2
A = np.array([[1, 0], [1, 1]])
assert np.allclose(A @ np.array([V1, V2]), [V1, W]) and round(np.linalg.det(A)) == 1
assert abs(np.linalg.det([V1, V2]) - 2.96) < 1e-12 and abs(np.linalg.det([V1, W]) - 2.96) < 1e-12
T = Torus(circle_profile(1.5, 0.75), el=48)
TS = np.linspace(0, 1, 721)

ALT = ("Left: dots of a slanted lattice in the plane. Two parallelograms share the bottom side, the arrow v1 from the "
       "origin. One has the second side v2, the other has the longer second side v1 plus v2. Right: a torus with a "
       "closed curve the long way around and a closed curve around the tube, which meet at one point.")


@figure("c8-larn-lattice", size=(5.2, 2.4), panels=2, share=False, ratios=(1.05, 1.0), alt=ALT)
def lattice(a, b):
    a.view(-1.6, 5.4, -1.3, 3.3)
    a.region([(0, 0), V1, W, V2], color="series1", k=0.85)
    a.region([(0, 0), V1, V1 + W, W], color="series2", k=0.85)
    for i in range(-3, 5):
        for j in range(-3, 5):
            p = i * V1 + j * V2
            if -1.5 < p[0] < 5.3 and -1.2 < p[1] < 3.2 and (i, j) != (0, 0):
                a.point(tuple(p), color="ink", r=1.4)
    for s, d in ((V1, V2), (V2, V1)):
        a.segment(tuple(s), tuple(s + d), color="series1", width=style.CTRL)
    for s, d in ((V1, W), (W, V1)):
        a.segment(tuple(s), tuple(s + d), color="series2", width=style.CTRL)
    a.arrow((0, 0), tuple(W), color="series2", width=style.CURVE)
    a.arrow((0, 0), tuple(V2), color="series1", width=style.CURVE)
    a.arrow((0, 0), tuple(V1), color="ink", width=style.CURVE)
    a.label(tuple(0.6 * V1), "v_1", pos="below", gap=4)
    a.label(tuple(V2), "v_2", pos="above left", gap=2)
    a.label(tuple(W), "v_1 + v_2", pos="above", gap=4)
    a.point((0, 0), "0", pos="below left", color="ink", r=1.8)
    b.view(-2.5, 2.5, -1.95, 1.95)
    T.mesh(b)
    T.outline(b)
    s0, u0 = 0.22, math.radians(-75)
    T.draw(b, [T.at(s0, u0 + 2 * math.pi * s) for s in TS], color="ink")
    T.draw(b, [T.at(s0 + s, u0) for s in TS], color="series1")
    assert T.visible(T.at(s0, u0))
    b.point(T.view(T.at(s0, u0)), color="ink", r=2.0)
