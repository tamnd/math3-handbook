"""N5, Chapter 1, fig:hol-multiplication.

Multiplication by w = 1 + i turns the plane by the angle pi/4 about 0 and scales it by |w| = sqrt 2. The triangle with
corners 0, 1 and z = 0.5 + 0.75i goes to the triangle with corners 0, w = 1 + i and wz = -0.25 + 1.25i. Each side is
multiplied by sqrt 2, so the two triangles are similar.

The method: the program computes wz and checks the ratios of the three sides and the angle of w.
"""

import cmath
import math

from mhb.figlib import FULL, figure

W = 1 + 1j
Z = 0.5 + 0.75j
WZ = W * Z
assert WZ == -0.25 + 1.25j
TRI = [0, 1, Z]
IMG = [W * p for p in TRI]
for i in range(3):
    p, q = TRI[i], TRI[(i + 1) % 3]
    assert abs(abs(W * q - W * p) / abs(q - p) - math.sqrt(2)) < 1e-12
assert abs(cmath.phase(W) - math.pi / 4) < 1e-12
ALT = ("The complex plane with two triangles that share the corner 0. The first, lightly shaded, has corners 0, 1 and "
       "0.5 + 0.75i. The second, larger and turned by 45 degrees, has corners 0, 1 + i and -0.25 + 1.25i. A small arc "
       "at 0 marks the angle pi/4 between 1 and 1 + i.")


def xy(z):
    return (z.real, z.imag)


@figure("n5-hol-multiplication", size=(FULL * 0.45, 2.0), alt=ALT)
def multiplication(c):
    c.view(-0.75, 1.45, -0.3, 1.55)
    c.axes(-0.6, 1.35, -0.15, 1.45, xlabel="x", ylabel="y", xticks=[1], yticks=[])
    # the small triangle over the large one, and then all the sides, so that both triangles show whole
    c.region([xy(p) for p in IMG], color="accent", k=0.8)
    c.region([xy(p) for p in TRI], color="muted", k=0.8)
    c.path([xy(p) for p in IMG], color="accent", closed=True)
    c.path([xy(p) for p in TRI], color="ink", closed=True)
    c.angle((0, 0), (1, 0), (1, 1), label=r"\pi/4", r=16)
    c.point(xy(Z), label="z", pos="right")
    c.point(xy(W), label="w", pos="right")
    c.point(xy(WZ), label="wz", pos="left")
