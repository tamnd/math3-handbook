"""N8, Chapter 8, fig:tdis-classes. Test functions and functionals are nested in opposite orders.

Left: C_c^oo inside S. The Gaussian e^(-pi x^2) is in S and has no zero, so it is not in C_c^oo.
Right: S' inside D'. The function e^x is in D' and not in S'. The program checks that e^(k/2) grows, the value of
e^x on the test functions of Section 8.2.
"""

import math

from mhb.figlib import FULL, figure

assert all(math.exp((k + 1) / 2) > 1.6 * math.exp(k / 2) for k in range(10))

ALT = ("Two panels with nested sets. Left: the set of smooth functions with compact support lies inside the Schwartz "
       "space, and the Gaussian is a point of the Schwartz space outside the smaller set. Right: the tempered "
       "distributions lie inside the set of all distributions, and the exponential function is a point outside the "
       "smaller set.")


def nest(c, inner, outer, name, ins):
    c.rounded_rect(0, 0, 4.6, 2.5, 0.35, color="ink")
    c.rounded_rect(0.3, 0.3, 2.6, 1.75, 0.3, color="accent", fill="accent!10")
    c.label((0.3, 2.12), outer, pos="right")
    c.label((0.5, 1.42), inner, pos="right", color="accent")
    c.point((3.2, 1.0), name, pos="right")
    c.point((1.0, 0.75), ins, pos="right")


@figure("n8-tdis-classes", size=(FULL * 0.9, 1.7), panels=2, alt=ALT)
def classes(left, right):
    nest(left, r"C_c^\infty(\mathbb{R})", r"\mathcal{S}(\mathbb{R})", r"e^{-\pi x^2}", r"\psi")
    nest(right, r"\mathcal{S}'(\mathbb{R})", r"\mathcal{D}'(\mathbb{R})", r"e^x", r"\delta")
