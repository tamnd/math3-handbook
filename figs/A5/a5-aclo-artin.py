"""A5, Chapter 11, fig:aclo-artin. Artin's construction of a field with a root of every polynomial.

Left: the ring R = Q[x_f], one variable for each monic f, with three of the generators f(x_f) of the ideal I.
Right: the field E_1 = R/m, where the class of x_f is a root of f. The program checks that the three sample
polynomials have no rational root, so their roots are new, and that each has a complex root (so the example is not
vacuous).
"""

from fractions import Fraction

import numpy as np

from mhb.figlib import figure

POLYS = {r"x^2 - 2": [1, 0, -2], r"x^2 + 1": [1, 0, 1], r"x^3 - x - 1": [1, 0, -1, -1]}
for c in POLYS.values():
    for r in (Fraction(1), Fraction(-1), Fraction(2), Fraction(-2)):  # rational root test, leading coefficient 1
        v = Fraction(0)
        for a in c:
            v = v * r + a
        assert v != 0
    assert len(np.roots(c)) == len(c) - 1

ALT = ("Two rounded boxes joined by an arrow labelled quotient by a maximal ideal m containing I. The left box shows "
       "the polynomial ring R over Q with one variable x sub f for each monic f, and three generators of I: x sub "
       "x squared minus 2, squared, minus 2; x sub x squared plus 1, squared, plus 1; and the cube of x sub x cubed "
       "minus x minus 1 minus that variable minus 1. The right box shows the field E1 with the classes of the same "
       "variables as roots: the square of the first is 2, the square of the second is minus 1, and the third "
       "satisfies its cubic.")


@figure("a5-aclo-artin", size=(5.1, 1.9), alt=ALT)
def artin(c):
    c.rounded_rect(-4.6, -1.35, -0.8, 1.35, 0.15, color="ink", width=0.6)
    c.rounded_rect(0.8, -1.35, 4.6, 1.35, 0.15, color="accent", width=0.6)
    c.label((-2.7, 0.95), r"R = \mathbb{Q}[\,x_f : f \text{ monic}\,]", pos="center", size="footnotesize")
    c.label((2.7, 0.95), r"E_1 = R/\mathfrak{m}", pos="center", size="footnotesize", color="accent")
    rows = [(r"x^2 - 2", r"x_{x^2-2}^2 - 2", r"\bar x_{x^2-2}^{\,2} = 2"),
            (r"x^2 + 1", r"x_{x^2+1}^2 + 1", r"\bar x_{x^2+1}^{\,2} = -1"),
            (r"x^3 - x - 1", r"x_{f}^3 - x_{f} - 1", r"\bar x_{f}^{\,3} = \bar x_{f} + 1")]
    for i, (name, gen, root) in enumerate(rows):
        y = 0.35 - 0.5 * i
        assert name in POLYS
        c.label((-2.7, y), gen + r"\in I", pos="center", size="footnotesize")
        c.label((2.7, y), root, pos="center", size="footnotesize", color="accent")
    c.text((-2.7, -1.15), r"with $f = x^3 - x - 1$ in the last row", size="scriptsize", color="muted")
    c.arrow((-0.7, 0), (0.7, 0), color="ink", width=0.7)
    c.label((0, 0), r"\text{mod } \mathfrak{m} \supseteq I", pos="above", size="footnotesize", gap=4)
    c.view(-4.7, 4.7, -1.45, 1.45)
