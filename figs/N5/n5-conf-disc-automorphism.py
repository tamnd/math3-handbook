"""N5, Chapter 9, fig:conf-disc-automorphism.

The circles |z| = 0.2, 0.4, 0.6, 0.8 and twelve radii of the unit disc, and their images under
phi_a(z) = (z - a)/(1 - conj(a) z) with a = 0.5. The circles go to circles, and the radii go to arcs of circles
through phi_a(0) = -0.5 and phi_a(infinity) = -1/conj(a) = -2.

The method: the program fits a circle through three image points of each curve and checks the other points; for the
radii it checks that the fitted circle passes through -0.5 and -2 (or that the image is a segment of the real axis).
"""

import cmath
import math

from mhb.figlib import FULL, figure

A = 0.5


def phi(z):
    return (z - A) / (1 - A.conjugate() * z)


def circle3(p, q, r):
    d = 2 * ((q - p).real * (r - p).imag - (q - p).imag * (r - p).real)
    bq, br = abs(q) ** 2 - abs(p) ** 2, abs(r) ** 2 - abs(p) ** 2
    c = complex((bq * (r - p).imag - br * (q - p).imag) / d, (br * (q - p).real - bq * (r - p).real) / d)
    return c, abs(p - c)


RS = (0.2, 0.4, 0.6, 0.8)
CIRC = [[r * cmath.exp(2j * math.pi * k / 240) for k in range(241)] for r in RS]
RADII = [[s / 100 * cmath.exp(1j * math.pi * j / 6) for s in range(101)] for j in range(12)]
assert abs(phi(0) + 0.5) < 1e-15 and abs(-1 / A.conjugate() + 2) < 1e-15
for pts in CIRC:
    w = [phi(z) for z in pts]
    c, r = circle3(w[0], w[80], w[160])
    assert all(abs(abs(x - c) - r) < 1e-9 for x in w)
for j, pts in enumerate(RADII):
    w = [phi(z) for z in pts]
    if j % 6 == 0:
        assert all(abs(x.imag) < 1e-12 for x in w)
        continue
    c, r = circle3(w[0], w[50], w[100])
    assert all(abs(abs(x - c) - r) < 1e-9 for x in w)
    assert abs(abs(-0.5 - c) - r) < 1e-9 and abs(abs(-2 - c) - r) < 1e-9

ALT = ("Left: the unit disc with four concentric circles and twelve radii. Right: their images under the disc "
       "automorphism with a = 0.5: four circles crowded to the left and twelve arcs that leave from the point -0.5.")


@figure("n5-conf-disc-automorphism", size=(FULL, 1.75), panels=2, share=False, aspect="equal", alt=ALT)
def automorphism(a, b):
    for c, f in ((a, lambda z: z), (b, phi)):
        c.view(-1.2, 1.2, -1.15, 1.2)
        c.circle((0, 0), 1, color="ink", width=1.0)
        for pts in CIRC:
            c.curve([(f(z).real, f(z).imag) for z in pts], color="accent", width=0.7)
        for pts in RADII:
            c.curve([(f(z).real, f(z).imag) for z in pts], color="muted", width=0.7)
    na, nb = len(a.items), len(b.items)
    a.point((0, 0), label="0", pos="below left")
    a.point((A, 0), label="a", pos="below right")
    a.caption = "circles and radii in $\\mathbb{D}$"
    b.point((-0.5, 0), label="-0.5", pos="below left")
    b.point((0, 0), label="0", pos="below right")
    for it in a.items[na:] + b.items[nb:]:
        if it["kind"] == "label":
            it["halo"] = True  # the point labels sit on the mesh of curves
    b.caption = "their images under $\\varphi_a$"
