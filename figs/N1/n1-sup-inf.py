"""N1, Chapter 1, fig:reals-sup-inf. A bounded set, its upper and lower bounds, its supremum and its infimum.

The set is A = {1 - 1/n : n >= 1} drawn on [0, 1] at four times scale: its infimum 0 is its least element, its
supremum 1 is not in A. The upper bounds fill the ray from 1 to the right, the lower bounds the ray from 0 to the
left. The method: the program lists the first 60 elements, checks that all lie in [0, 1), that 0 is one of them,
and that they come within 1/60 of 1.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

A = [1 - Fraction(1, n) for n in range(1, 61)]
assert min(A) == 0 and all(0 <= a < 1 for a in A) and 1 - max(A) == Fraction(1, 60)
S = 4.0   # the drawing unit: one unit of x is 4 cm wide

ALT = ("A number line from -0.5 to 1.5 with dots at 0, 1/2, 2/3, 3/4 and more dots crowding toward 1. A thick ray "
       "from 1 to the right is marked upper bounds, with an open circle at 1 labelled sup A. A thick grey ray from 0 "
       "to the left is marked lower bounds, with a filled dot at 0 labelled inf A.")


@figure("n1-sup-inf", size=(FULL, 1.2), alt=ALT)
def sup_inf(c):
    c.path([(-0.5 * S, 0), (1.55 * S, 0)], color="ink", width=style.AXIS, arrow="<->")
    for t in (-0.5, 0.5, 1.5):
        c.tick((t * S, 0), (0, 1), length=3.0)
        c.label((t * S, 0), f"{t:g}", pos="below", size="footnotesize", gap=3)
    c.path([(S, 0), (1.55 * S, 0)], color="accent", width=style.CURVE * 1.8)
    c.path([(-0.5 * S, 0), (0, 0)], color="muted", width=style.CURVE * 1.8)
    for a in A:
        c.point((float(a) * S, 0), r=1.4 if a.denominator < 12 else 0.8)
    c.point((S, 0), color="accent", hollow=True, r=2.3)
    c.label((S, 0), r"\sup A = 1", pos="below", color="accent", gap=4)
    c.point((0, 0), r=2.0)
    c.label((0, 0), r"\inf A = 0", pos="below", gap=4)
    c.text((1.28 * S, 0.3), "upper bounds", pos="above", color="accent", size="footnotesize")
    c.text((-0.25 * S, 0.3), "lower bounds", pos="above", color="muted", size="footnotesize")
    c.text((0.5 * S, 0.3), "the set $A$", pos="above", size="footnotesize")
