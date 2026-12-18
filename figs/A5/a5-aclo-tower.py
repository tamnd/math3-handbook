"""A5, Chapter 11, fig:aclo-tower. A transcendence basis splits an extension into two layers.

Left: K inside K(B), purely transcendental of degree |B|, inside L, algebraic. Right: Q inside Q(x, y) inside
Q(x, y, s) with s = sqrt(x^2 + y^2). The program checks that s satisfies X^2 - (x^2 + y^2) at rational points where
x^2 + y^2 is a square (Pythagorean triples), and that this X^2 - (x^2 + y^2) has no root in Q(x, y) at the level of
degrees: x^2 + y^2 has total degree 2 and is not a square in Q[x, y], since a square (ax + by + c)^2 would need
a^2 = 1, b^2 = 1, 2ab = 0.
"""

import itertools
from fractions import Fraction

from mhb.figlib import figure

for p, q in itertools.product(range(1, 6), repeat=2):
    x, y, s = Fraction(p * p - q * q), Fraction(2 * p * q), Fraction(p * p + q * q)
    assert s * s - (x * x + y * y) == 0
assert not any(a * a == 1 and b * b == 1 and 2 * a * b == 0 for a in (-1, 1) for b in (-1, 1))

ALT = ("Two vertical towers of three fields. Left: K at the bottom, K of B in the middle, L at the top. The lower "
       "edge is labelled purely transcendental, degree the size of B, and the upper edge algebraic. Right: Q at the "
       "bottom, Q of x, y in the middle, and Q of x, y and the square root of x squared plus y squared at the top. "
       "The lower edge is labelled transcendence degree 2 and the upper edge degree 2.")

LEFT = [r"K", r"K(B)", r"L"]
RIGHT = [r"\mathbb{Q}", r"\mathbb{Q}(x, y)", r"\mathbb{Q}(x, y, \sqrt{x^2 + y^2})"]
NOTES_L = [r"\text{purely transcendental}", r"\text{algebraic}"]
NOTES_R = [r"\operatorname{trdeg} = 2", r"\text{degree } 2"]


def tower(c, names, notes, widths):
    for i, (name, w) in enumerate(zip(names, widths)):
        y = 1.1 * i
        if i:
            c.segment((0, y - 1.1 + 0.25), (0, y - 0.25), color="ink", width=0.6)
            c.label((0.08, y - 0.55), notes[i - 1], pos="right", size="footnotesize", color="accent")
        c.rounded_rect(-w, y - 0.25, w, y + 0.25, 0.08, color="ink", width=0.6, fill="white")
        c.label((0, y), name, pos="center", size="footnotesize")
    c.view(-2.0, 2.4, -0.4, 2.6)


@figure("a5-aclo-tower", size=(4.6, 2.0), panels=2, share=True, alt=ALT)
def towers(a, b):
    tower(a, LEFT, NOTES_L, [0.35, 0.55, 0.35])
    tower(b, RIGHT, NOTES_R, [0.35, 0.75, 1.55])
