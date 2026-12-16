"""A4, Chapter 6, fig:irrt-factor-bound. The bound on the coefficients of a factor.

f = x^6 + x^5 - 3x^4 + x^3 + x^2 - 9x + 3 = (x^3 - 3x + 1)(x^3 + x^2 + 3), and B = 1 + max |a_i|/|a_n| = 10. Left:
the six complex roots of f, inside the circle of radius B. Right: the bounds C(3, j) 10^(3 - j) on the coefficients
of a monic factor of degree 3, beside the absolute values 1, 3, 0, 1 of the coefficients of x^3 - 3x + 1. The program
checks the product, finds the roots with numpy, and checks that each lies inside the circle and that each
coefficient of both factors is within its bound.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

F = [3, -9, 1, 1, -3, 1, 1]                # from the constant term up
G, H = [1, -3, 0, 1], [3, 0, 1, 1]
prod = [0] * 7
for i, a in enumerate(G):
    for j, b in enumerate(H):
        prod[i + j] += a * b
assert prod == F
B = 1 + max(abs(a) for a in F[:-1]) / abs(F[-1])
assert B == 10
ROOTS = np.roots(F[::-1])
assert len(ROOTS) == 6 and max(abs(ROOTS)) < 1.9 and max(abs(ROOTS)) > 1.85
BOUND = [math.comb(3, j) * 10 ** (3 - j) for j in range(4)]
assert BOUND == [1000, 300, 30, 1]
assert all(abs(g) <= b and abs(h) <= b for g, h, b in zip(G, H, BOUND))

ALT = ("Two panels. Left: the complex plane with a circle of radius 10 about 0, and the six roots of f as dots, all "
       "within the dashed circle of radius 1.9 about 0, so they crowd near the centre. Right: four pairs of columns over j = 0, 1, 2, 3 on a "
       "logarithmic scale from 1 to 1000. The tall columns are the bounds 1000, 300, 30 and 1; the short columns "
       "are the coefficients 1, 3, 0 and 1 of x^3 - 3x + 1, where the 0 has no column.")


LIFT = 0.3                                  # the scale starts at 10^(-0.3), so that a 1 shows


@figure("a4-irrt-factor-bound", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def bound(a, b):
    a.axes(-11, 11, -11, 11, xlabel="", ylabel="", xticks=(), yticks=(), zero="", over=0.8)
    a.circle((0, 0), B, color="accent", width=1.0)
    a.label((B * 0.72, B * 0.72), "|z| = 10", pos="above right", size="scriptsize", color="accent")
    a.circle((0, 0), 1.9, color="muted", width=0.5, dash="dashed")
    for z in ROOTS:
        a.point((z.real, z.imag), color="ink", r=1.1)
    b.axes(-0.6, 3.6, 0, 3.5, xlabel="j", ylabel="", xticks=range(4), yticks=[LIFT + k for k in range(4)],
           yticklabels=["1", "10", "100", "1000"], grid=True, origin=(-0.6, 0), zero="", over=0.3)
    for j in range(4):
        hb = LIFT + math.log10(BOUND[j])
        b.polygon([(j - 0.32, 0), (j, 0), (j, hb), (j - 0.32, hb)], color="accent", width=0.5,
                  fill=tint("accent", 0.6))
        g = abs(G[j])
        if g:
            hg = LIFT + math.log10(g)
            b.polygon([(j, 0), (j + 0.32, 0), (j + 0.32, hg), (j, hg)], color="ink", width=0.5,
                      fill=tint("muted", 0.55))
        b.label((j - 0.16, hb), str(BOUND[j]), pos="above", size="tiny")
