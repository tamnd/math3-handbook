"""A5, Chapter 4, fig:sepn-inseparable. Five roots in characteristic 0, one root of multiplicity 5 in characteristic 5.

Left: the five roots of x^5 - 2 in C, on the circle of radius 2^(1/5) = 1.1487.... Right: over F_5(t) the
polynomial x^5 - t is (x - beta)^5 with beta^5 = t, by the Frobenius rule (a - b)^5 = a^5 - b^5, so its five roots
merge into one. The program checks the five roots and the binomial coefficients of (x - beta)^5 modulo 5.
"""

import cmath
import math

from mhb.figlib import figure

R = 2 ** 0.2
ROOTS = [R * cmath.exp(2j * math.pi * k / 5) for k in range(5)]
assert all(abs(z ** 5 - 2) < 1e-12 for z in ROOTS)
assert len({(round(z.real, 6), round(z.imag, 6)) for z in ROOTS}) == 5
assert [math.comb(5, k) % 5 for k in range(1, 5)] == [0, 0, 0, 0]

ALT = ("Two panels. Left: the complex plane with five dots evenly spaced on a dashed circle, the five roots of x to "
       "the fifth minus 2, above the words characteristic 0, five roots. Right: a single large dot beta in a dashed "
       "ring, above the formula x to the fifth minus t equals (x minus beta) to the fifth, above the words "
       "characteristic 5, one root of multiplicity 5.")


@figure("a5-sepn-inseparable", size=(5.0, 2.3), panels=2, share=True, alt=ALT)
def merge(a, b):
    for c in (a, b):
        c.view(-1.8, 1.8, -2.15, 1.6)
    a.segment((-1.7, 0), (1.7, 0), color="muted", width=0.4)
    a.segment((0, -1.5), (0, 1.5), color="muted", width=0.4)
    a.circle((0, 0), R, color="muted", width=0.5, dash="dashed")
    for z in ROOTS:
        a.point((z.real, z.imag), color="accent", r=2.4)
    a.label((0, 1.3), "x^5 - 2", pos="above left", size="footnotesize")
    a.text((0, -1.85), "characteristic 0: five roots", size="footnotesize")

    b.circle((0, 0.1), 0.42, color="muted", width=0.5, dash="dashed")
    b.point((0, 0.1), color="accent", r=4.0)
    b.label((0.33, 0.43), r"\beta", pos="above right")
    b.label((0, -0.5), r"x^5 - t = (x - \beta)^5", pos="below", size="footnotesize")
    b.text((0, -1.85), "characteristic 5: one root of multiplicity 5", size="footnotesize")
