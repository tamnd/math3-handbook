"""G2, Chapter 4, fig:wpg-lattices. The five types of plane lattices, each with a reduced basis.

The program reduces each basis by the algorithm of Section 4.7, checks the two inequalities of a reduced basis, and
checks that the conditions of the five types in Section 4.3 give the type in the caption of each panel.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

BASES = {"oblique": ((0.6, 0.0), (0.21, 0.51)), "rectangular": ((0.6, 0.0), (0.0, 0.45)),
         "centred": ((0.6, 0.0), (0.3, 0.45)), "square": ((0.5, 0.0), (0.0, 0.5)),
         "hexagonal": ((0.55, 0.0), (0.275, 0.55 * math.sqrt(3) / 2))}


def reduce(u, v):
    u, v = np.array(u), np.array(v)
    if v @ v < u @ u:
        u, v = v, u
    while True:
        v = v - round(float(u @ v) / float(u @ u)) * u
        if v @ v >= u @ u - 1e-12:
            return u, v
        u, v = v, u


def kind(u, v):
    uu, vv, uv = u @ u, v @ v, abs(u @ v)
    eq = lambda x, y: abs(x - y) < 1e-9
    if eq(uu, vv) and eq(uv, 0):
        return "square"
    if eq(uu, vv) and eq(2 * uv, uu):
        return "hexagonal"
    if eq(uv, 0):
        return "rectangular"
    if eq(uu, vv) or eq(2 * uv, uu):
        return "centred"
    return "oblique"


RED = {}
for name, (u, v) in BASES.items():
    a, b = reduce(u, v)
    assert a @ a <= b @ b + 1e-12 and 2 * abs(a @ b) <= a @ a + 1e-12
    assert abs(abs(a[0] * b[1] - a[1] * b[0]) - abs(u[0] * v[1] - u[1] * v[0])) < 1e-12
    if a @ b < 0:
        b = -b
    assert kind(a, b) == name, (name, kind(a, b))
    RED[name] = (a, b)

ALT = ("Five panels of dots in the plane, each a lattice, with two coloured arrows from one dot for a reduced basis "
       "and the cell they span shaded: oblique, rectangular, centred rectangular with two arrows of equal length, "
       "square, and hexagonal with arrows at 60 degrees.")


@figure("g2-wpg-lattices", size=(FULL, 1.45), panels=5, alt=ALT)
def lattices(*cs):
    for c, (name, (u, v)) in zip(cs, RED.items()):
        c.view(-0.8, 0.8, -0.6, 0.95)
        u0, v0 = np.array(BASES[name][0]), np.array(BASES[name][1])
        for i in range(-4, 5):
            for j in range(-4, 5):
                p = i * u0 + j * v0
                if abs(p[0]) <= 0.78 and -0.58 <= p[1] <= 0.93:
                    c.point(p, r=1.3)
        c.region([np.zeros(2), u, u + v, v], k=0.8)
        c.arrow((0, 0), u, color="accent", width=1.1)
        c.arrow((0, 0), v, color="accent", width=1.1)
        for w, o, name_ in ((u, v, "u"), (v, u, "v")):
            n = np.array([-w[1], w[0]])
            if n @ o > 0:
                n = -n
            c.label(0.5 * w, name_, pos=float(np.degrees(np.arctan2(n[1], n[0]))), color="accent")
        c.caption = name
