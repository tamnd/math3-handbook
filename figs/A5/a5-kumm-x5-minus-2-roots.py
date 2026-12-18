"""A5, Chapter 8, fig:kumm-x5-minus-2-roots. The five roots of x^5 - 2.

They are alpha_k = zeta^k alpha for k = 0, ..., 4, with alpha the real fifth root of 2 and zeta = e^(2 pi i/5): the
corners of a regular pentagon on the circle of radius alpha. Complex conjugation is k -> -k, so it swaps alpha_1 with
alpha_4 and alpha_2 with alpha_3. The program checks that each point is a root and that conjugation acts as stated.
"""

import cmath
import math

from mhb.figlib import figure

A = 2 ** (1 / 5)
assert abs(A - 1.1487) < 1e-4
Z = cmath.exp(2j * math.pi / 5)
ROOTS = [Z ** k * A for k in range(5)]
assert all(abs(r ** 5 - 2) < 1e-12 for r in ROOTS)
assert all(abs(ROOTS[k].conjugate() - ROOTS[(-k) % 5]) < 1e-12 for k in range(5))

POS = ["above right", "above right", "above left", "below left", "below right"]

ALT = ("The complex plane with a dashed circle of radius about 1.15. Five dots on it form a regular pentagon: alpha 0 "
       "on the positive real axis, alpha 1 and alpha 2 above, alpha 3 and alpha 4 below. Dashed vertical lines join "
       "alpha 1 to alpha 4 and alpha 2 to alpha 3, the pairs swapped by complex conjugation.")


@figure("a5-kumm-x5-minus-2-roots", size=(3.0, 2.6), alt=ALT)
def roots(c):
    c.axes(-1.55, 1.6, -1.4, 1.4, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(), yticks=(),
           zero="")
    c.circle((0, 0), A, color="muted", width=0.5, dash="dashed")
    pts = [(z.real, z.imag) for z in ROOTS]
    c.polygon(pts, color="accent", width=0.6, fill=None)
    for k in (1, 2):
        c.helper(pts[k], pts[5 - k])
    for k, (p, pos) in enumerate(zip(pts, POS)):
        c.point(p, rf"\alpha_{k}", pos=pos, color="accent", r=2.4, lcolor="ink")
