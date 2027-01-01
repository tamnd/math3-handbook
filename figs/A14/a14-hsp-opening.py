"""A14, Chapter 7, fig:hsp-opening. Three classes that identities do not define, each with an operator that takes a
member out of the class: the product Q x Q of two fields, the quotient Z/4 of the domain Z, and the quotient Z/2 of
the torsion-free group Z. Checked: (1, 0)(0, 1) = (0, 0) in Q x Q with both factors nonzero, 2 * 2 = 0 in Z/4 with
2 nonzero, and 1 + 1 = 0 in Z/2 with 1 nonzero."""

from fractions import Fraction

from mhb.figlib import figure


def mul2(a, b):
    return (a[0] * b[0], a[1] * b[1])


ONE0, ZERO1 = (Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))
assert ONE0 != (0, 0) and ZERO1 != (0, 0) and mul2(ONE0, ZERO1) == (0, 0)   # zero divisors, so no field
assert 2 % 4 != 0 and (2 * 2) % 4 == 0                                       # Z/4 is no domain
assert 1 % 2 != 0 and (1 + 1) % 2 == 0                                       # Z/2 has torsion

ALT = ("Three panels side by side. Left: the class of the fields; an arrow marked P goes from Q to Q times Q, where "
       "(1,0) times (0,1) is 0. Middle: the class of the integral domains; an arrow marked H goes from Z to Z/4, "
       "where 2 times 2 is 0. Right: the class of the torsion-free groups; an arrow marked H goes from Z to Z/2, "
       "where 1 + 1 is 0.")

COLS = [("fields", r"\mathbb{Q}", r"\mathbb{Q} \times \mathbb{Q}", r"\mathsf{P}", r"(1, 0)(0, 1) = (0, 0)"),
        ("integral domains", r"\mathbb{Z}", r"\mathbb{Z}/4", r"\mathsf{H}", r"2 \cdot 2 = 0"),
        ("torsion-free groups", r"\mathbb{Z}", r"\mathbb{Z}/2", r"\mathsf{H}", r"1 + 1 = 0")]


@figure("a14-hsp-opening", size=(5.3, 1.4), alt=ALT)
def opening(c):
    for k, (name, a, b, op, fact) in enumerate(COLS):
        x = 2.0 * k
        c.text((x + 0.75, 1.0), name, size="scriptsize")
        c.label((x, 0.45), a, pos="center")
        c.label((x + 1.45, 0.45), b, pos="center")
        c.arrow((x + 0.2, 0.45), (x + 0.95, 0.45), label=op, pos="above", at=0.5)
        c.label((x + 1.45, -0.05), fact, pos="center", size="scriptsize", color="accent")
