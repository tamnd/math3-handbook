"""G17, Chapter 4, fig:hypg-product.

A triangle in the disc model of the hyperbolic plane, and the tripod with the same distances between its ends. On each
side a point divides the side into two Gromov products. The program computes the products from the distances and checks
the sums.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def shift(z, v):
    return (v + z) / (1 + z.conjugate() * v)


def dist(z, w):
    return 2 * math.atanh(abs((w - z) / (1 - z.conjugate() * w)))


def along(z, w, s):
    u = (w - z) / (1 - z.conjugate() * w)
    return shift(z, math.tanh(s / 2) * u / abs(u))


def piece(z, w, s, n=40):
    # the first part of the length s of the segment from z to w
    return [along(z, w, s * i / n) for i in range(n + 1)]


O, Y, Z = 0.86 * cmath.exp(1j * math.radians(215)), 0.93 * cmath.exp(1j * math.radians(-28)), 0.9 * cmath.exp(1.75j)


def product(y, z, o):
    return (dist(o, y) + dist(o, z) - dist(y, z)) / 2


LEG = {O: product(Y, Z, O), Y: product(O, Z, Y), Z: product(O, Y, Z)}
for p, q in ((O, Y), (Y, Z), (Z, O)):
    assert math.isclose(LEG[p] + LEG[q], dist(p, q), abs_tol=1e-9)
    assert abs(along(p, q, LEG[p]) - along(q, p, LEG[q])) < 1e-9
COLOR = {O: "series1", Y: "series2", Z: "series3"}
NAME = {O: "o", Y: "y", Z: "z"}
TIP = {p: LEG[p] * cmath.exp(1j * math.radians(t)) for p, t in ((O, 210), (Y, -30), (Z, 90))}
WORD = {O: r"(y \mid z)_o", Y: r"(o \mid z)_y", Z: r"(o \mid y)_z"}
ALT = ("Left: a triangle with the corners o, y and z in a disc. A marked point on each side divides it into two parts. "
       "The two parts that meet in a corner have the same colour and the same length. Right: a tripod with the ends o, "
       "y and z. Its legs have the three colours and carry the Gromov products as their lengths.")


def xy(pts):
    return [(z.real, z.imag) for z in pts]


@figure("g17-hypg-product", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def product_figure(a, b):
    a.view(-1.06, 1.06, -1.06, 1.06)
    a.circle((0, 0), 1.0, color="muted", width=0.6)
    for p, q in ((O, Y), (Y, Z), (Z, O)):
        a.path(xy(piece(p, q, LEG[p])), color=COLOR[p], width=1.8)
        a.path(xy(piece(q, p, LEG[q])), color=COLOR[q], width=1.8)
    for p, q in ((O, Y), (Y, Z), (Z, O)):
        m = along(p, q, LEG[p])
        a.point((m.real, m.imag), r=1.9)
    size = max(LEG.values())
    b.view(-1.05 * size, 1.05 * size, -0.85 * size, 1.25 * size)
    for p, t in TIP.items():
        b.path([(0, 0), (t.real, t.imag)], color=COLOR[p], width=1.8)
    for p, pos in ((O, "below"), (Y, "below right"), (Z, "left")):
        a.point((p.real, p.imag), NAME[p], pos=pos, r=1.9)
    for p, pos in ((O, "below left"), (Y, "below right"), (Z, "above")):
        b.point((TIP[p].real, TIP[p].imag), NAME[p], pos=pos, r=1.9)
    for p, pos in ((O, "above left"), (Y, "above right"), (Z, "right")):
        h = TIP[p] / 2
        b.label((h.real, h.imag), WORD[p], pos=pos, color=COLOR[p], size="footnotesize")
    b.point((0, 0), r=1.9)
    a.caption = "a triangle in the disc"
    b.caption = "its tripod"
