"""T4, Chapter 12, fig:bsdm-frey.

The cubic x(x - A)(x + B) of the Frey curve y^2 = x(x - A)(x + B), for the toy values A = 3, B = 5, C = A + B = 8,
with its roots -B, 0 and A on the x-axis. Braces mark the gaps B, A and A + B = C between the roots. For a
solution of a^p + b^p = c^p the three gaps are p-th powers, and the discriminant 16 (ABC)^2 is 16 (abc)^(2p).

The method: the program checks the three roots, the gaps, and the discriminant 16 (ABC)^2 = 16 * 120^2 =
230400 from the general formula -b2^2 b8 - 8 b4^3 - 27 b6^2 + 9 b2 b4 b6 for y^2 = x^3 + (B - A) x^2 - AB x.
The cubic takes its local maximum 36 at x = -3 and its local minimum -400/27 at x = 5/3.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

A, B = 3, 5
C = A + B


def cubic(x):
    return x * (x - A) * (x + B)


assert [cubic(r) for r in (-B, 0, A)] == [0, 0, 0]
assert (0 - (-B), A - 0, A - (-B)) == (B, A, C)
a2, a4 = B - A, -A * B
b2, b4, b6, b8 = 4 * a2, 2 * a4, 0, -a4 * a4
disc = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
assert disc == 16 * (A * B * C) ** 2 == 230400
assert cubic(-3) == 36 and cubic(Fraction(5, 3)) == Fraction(-400, 27)

ALT = ("The graph of a cubic over x from about -5.8 to 4.1. It rises from below, crosses the x-axis at -5, peaks at "
       "36 near x = -3, falls through 0 to a dip near x = 1.7, and rises through 3. Below the axis, braces mark the "
       "gap B from -5 to 0, the gap A from 0 to 3, and a longer brace the gap A + B = C from -5 to 3.")


@figure("t4-bsdm-frey", size=(FULL, 2.6), aspect="auto", alt=ALT)
def frey(c):
    c.view(-7.2, 5.4, -46, 50)
    c.path([(-6.9, 0), (4.9, 0)], color="ink", width=0.5, arrow="->")
    c.label((4.9, 0), "x", pos="right")
    c.function(cubic, -6.5, 4.3, ymax=44, color="accent")
    c.point((-B, 0), "-B", pos="above left")
    c.point((0, 0), "0", pos="above right")
    c.point((A, 0), "A", pos="above left")
    c.brace((0, -21), (-B, -21), "B", size="small")
    c.brace((A, -21), (0, -21), "A", size="small")
    c.brace((A, -36), (-B, -36), "A + B = C", size="small")
