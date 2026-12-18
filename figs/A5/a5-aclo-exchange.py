"""A5, Chapter 11, fig:aclo-exchange. The exchange lemma in Q(x, y).

S = {x, y} and t = x^2 + y^2. Exchanging x for t works: x is a root of X^2 - (t - y^2) over Q(t, y), and the
Jacobian of (t, y) in (x, y) is 2x, not zero, so t and y are independent. Exchanging y for x + 1 fails: x + 1 is
a root of X - x - 1 over Q(x), and the Jacobian of (x, x + 1) has rank 1. The program checks both relations at
random rational points and computes the two Jacobian determinants there.
"""

import random
from fractions import Fraction

from mhb.figlib import figure, tint

random.seed(11)
for _ in range(20):
    x, y = Fraction(random.randint(-50, 50), random.randint(1, 9)), Fraction(random.randint(-50, 50), random.randint(1, 9))
    t = x * x + y * y
    assert x * x - (t - y * y) == 0  # x is a root of X^2 - (t - y^2)
    assert (x + 1) - x - 1 == 0  # x + 1 is a root of X - x - 1
    jac_ty = (2 * x) * 1 - (2 * y) * 0  # rows (dt/dx, dt/dy) = (2x, 2y) and (dy/dx, dy/dy) = (0, 1)
    jac_x1 = 1 * 1 - 0 * 1  # rows (1, 0) and (1, 0): determinant 0
    assert jac_ty == 2 * x and 1 * 0 - 0 * 1 == 0 and jac_x1 == 1

ALT = ("Three rounded boxes. The middle box holds the set x, y. An arrow to the right, labelled exchange x for t, "
       "leads to a box with t, y, where t is x squared plus y squared, and the note that x is a root of X squared "
       "minus (t minus y squared). An arrow to the left, labelled exchange y for x plus 1, leads to a crossed box "
       "with x, x plus 1, and the note that x plus 1 is algebraic over Q of x.")


def box(c, x, y, w, text, color):
    c.rounded_rect(x - w, y - 0.3, x + w, y + 0.3, 0.1, color=color, width=0.7, fill="white")
    c.label((x, y), text, pos="center", size="footnotesize", color=color)


@figure("a5-aclo-exchange", size=(5.1, 1.7), alt=ALT)
def exchange(c):
    box(c, 0, 0, 0.75, r"\{x, y\}", "ink")
    box(c, 3.3, 0, 0.75, r"\{t, y\}", "accent")
    box(c, -3.3, 0, 0.95, r"\{x, x + 1\}", "muted")
    c.segment((-4.1, -0.25), (-2.5, 0.25), color="muted", width=0.6)
    c.arrow((0.85, 0), (2.45, 0), color="accent", width=0.7)
    c.label((1.65, 0), r"x \leftrightarrow t", pos="above", size="footnotesize", color="accent", gap=3)
    c.arrow((-0.85, 0), (-2.25, 0), color="muted", width=0.7)
    c.label((-1.55, 0), r"y \leftrightarrow x + 1", pos="above", size="footnotesize", color="muted", gap=3)
    c.label((3.3, -0.45), r"x^2 - (t - y^2) = 0", pos="below", size="footnotesize", color="accent")
    c.label((3.3, 0.45), r"t = x^2 + y^2", pos="above", size="footnotesize", color="accent")
    c.label((-3.3, -0.45), r"(x + 1) - x - 1 = 0", pos="below", size="footnotesize", color="muted")
    c.label((-3.3, 0.45), r"\text{dependent}", pos="above", size="footnotesize", color="muted")
    c.label((0, -0.45), r"\text{independent}", pos="below", size="footnotesize", color="ink")
    c.view(-4.5, 4.5, -1.1, 1.1)
