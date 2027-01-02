"""T6, Chapter 3, fig:lgco-algebras. The group Br(K_3/Q_p) as the three points 0, 1/3, 2/3 of the circle Q/Z.

The program takes the invariant of the cyclic algebra (K_3/Q_p, Frob, p^j) to be j/3 modulo 1, as Section 7 proves,
and checks that the opposite algebra (the inverse, -x) and the square (2x) both exchange the classes of A_1 and A_2
and fix the class 0 of the matrix algebra.
"""

from fractions import Fraction
from math import cos, radians, sin

from mhb.figlib import FULL, figure
from mhb.figlib import style

INV = {"M_3(\\mathbb{Q}_p)": Fraction(0), "A_1": Fraction(1, 3), "A_2": Fraction(2, 3)}
CLASSES = set(INV.values())
assert {(-x) % 1 for x in CLASSES} == CLASSES and {(2 * x) % 1 for x in CLASSES} == CLASSES
assert (-INV["A_1"]) % 1 == INV["A_2"] and (2 * INV["A_1"]) % 1 == INV["A_2"] and (-INV["A_2"]) % 1 == INV["A_1"]

R = 1.0


def at(t, r=R):
    a = radians(90 - 360 * float(t))
    return (r * cos(a), r * sin(a))


ALT = ("A circle for Q/Z with three points. At the top is 0, marked M_3(Q_p), the class of the matrix algebra. Going "
       "clockwise, the point 1/3 is marked A_1 and the point 2/3 is marked A_2. A double arrow marked op joins A_1 and "
       "A_2 across the lower part of the circle.")


@figure("t6-lgco-algebras", size=(FULL * 0.8, 2.3), alt=ALT)
def plot(c):
    c.view(-2.4, 2.4, -1.25, 1.55)
    c.circle((0, 0), R, color="muted", width=style.VECTOR)
    for name, t in INV.items():
        color = "ink" if t == 0 else "accent"
        c.point(at(t), color=color, r=2.0)
        frac = "0" if t == 0 else rf"\tfrac{{{t.numerator}}}{{{t.denominator}}}"
        x, y = at(t, R - 0.24 if t == 0 else R - 0.3)
        c.label((x, y if t == 0 else y + 0.3), frac, pos="center", size="footnotesize", color="muted", gap=0)
        c.label(at(t, R + 0.42 if t else R + 0.25), name, pos="center", size="small", color=color, gap=0)
    p, q = at(INV["A_1"], R - 0.12), at(INV["A_2"], R - 0.12)
    c.arrow(p, q, both=True, color="accent", width=style.VECTOR)
    c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 0.2), r"\mathrm{op}", pos="center", size="footnotesize",
            color="accent", gap=0)
