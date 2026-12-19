"""T4, Chapter 2, fig:glaw-j-line.

The j-line: the real part of the line of values of j, from -500 to 3400. The values 0 and 1728 are marked, with the
running curves y^2 = x^3 + 1 and y^2 = x^3 - 2 at j = 0, y^2 = x^3 - x at j = 1728, and the curve
y^2 + y = x^3 - x of conductor 37 at j = 110592/37, about 2989.

The method: the program computes j = c4^3/Delta from the coefficients [a1, a2, a3, a4, a6] of each curve with exact
fractions, by the formulas of the chapter, and places each curve at its value.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def j_of(a1, a2, a3, a4, a6):
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    delta = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    return Fr(c4 ** 3, delta)


CURVES = [(r"y^2 = x^3 + 1", (0, 0, 0, 0, 1)), (r"y^2 = x^3 - 2", (0, 0, 0, 0, -2)),
          (r"y^2 = x^3 - x", (0, 0, 0, -1, 0)), (r"y^2 + y = x^3 - x", (0, 0, 1, -1, 0))]
JS = [j_of(*a) for _, a in CURVES]
assert JS == [0, 0, 1728, Fr(110592, 37)]

ALT = ("A horizontal line labelled j with three marked points. At 0 sit the curves y^2 = x^3 + 1 and y^2 = x^3 - 2, at "
       "1728 the curve y^2 = x^3 - x, and at 110592/37, a little to the right of 1728, the curve y^2 + y = x^3 - x.")


@figure("t4-glaw-j-line", size=(FULL, 1.3), aspect="auto", alt=ALT)
def jline(c):
    c.view(-900, 3900, -0.9, 1.6)
    c.arrow((-700, 0), (3700, 0), color="ink", width=0.6)
    c.label((3700, 0), "j", pos="right")
    for v, name in ((0, "0"), (1728, "1728"), (float(JS[3]), r"110592/37")):
        c.point((v, 0))
        c.label((v, 0), name, pos="below", gap=4)
    c.label((0, 0.35), CURVES[1][0], pos="above", size="small")
    c.label((0, 0.95), CURVES[0][0], pos="above", size="small")
    c.label((1728, 0.35), CURVES[2][0], pos="above", size="small")
    c.label((float(JS[3]), 0.35), CURVES[3][0], pos="above", size="small")
