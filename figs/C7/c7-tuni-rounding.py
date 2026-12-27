"""C7, Chapter 7, fig:tuni-rounding. A sum of two inequalities moves inward until its line meets a whole point.

The rows x + y <= 6 and 5x + 9y <= 45 with the weights 3/4 and 1/4 give 2x + 3y <= 63/4. The program checks the sum, that
no whole point has 15 < 2x + 3y <= 63/4, and that the line with 15 meets two whole points of the polygon."""

from fractions import Fraction as F

from mhb.figlib import figure, tint

y1, y2 = F(3, 4), F(1, 4)
assert (y1 * 1 + y2 * 5, y1 * 1 + y2 * 9, y1 * 6 + y2 * 45) == (2, 3, F(63, 4))
assert 2 * F(9, 4) + 3 * F(15, 4) == F(63, 4)
Z = [(x, y) for x in range(7) for y in range(7) if x + y <= 6 and 5 * x + 9 * y <= 45]
assert [z for z in Z if 2 * z[0] + 3 * z[1] >= 15] == [(0, 5), (3, 3)]


def line(a, b, r, x):
    return (r - a * x) / b


ALT = ("The upper part of the polygon with the corners (0, 5), (9/4, 15/4) and (6, 0). A dashed line 2x + 3y = 15.75 passes through the corner "
       "(9/4, 15/4), outside the polygon elsewhere. A thick parallel line 2x + 3y = 15 passes through the whole points (0, 5) and (3, 3). Short "
       "arrows point from the dashed line to the thick line. The thin triangle between the thick line and the corner is shaded.")


@figure("c7-tuni-rounding", size=(3.9, 2.7), alt=ALT)
def rounding(c):
    c.view(-0.8, 5.6, 1.7, 6.0)
    c.polygon([(0, 1.9), (4.1, 1.9), (2.25, 3.75), (0, 5)], fill=tint("accent", 0.92), color=None)
    c.polygon([(0, 5), (2.25, 3.75), (3, 3)], fill=tint("accent", 0.55), color=None)
    c.segment((0, 5), (2.25, 3.75), color="ink", width=0.8)
    c.segment((2.25, 3.75), (4.1, 1.9), color="ink", width=0.8)
    c.segment((0, 1.9), (0, 5.7), color="muted", width=0.5)
    c.segment((-0.3, line(2, 3, 15.75, -0.3)), (4.6, line(2, 3, 15.75, 4.6)), color="ink", width=0.9, dash="dashed")
    c.segment((-0.3, line(2, 3, 15, -0.3)), (4.6, line(2, 3, 15, 4.6)), color="accent", width=1.6)
    for x in (0.75, 3.9):
        c.arrow((x, line(2, 3, 15.75, x) - 0.02), (x - 0.07, line(2, 3, 15, x - 0.07) + 0.03), color="ink", width=0.7)
    for z in Z:
        if z[1] >= 2:
            c.point(z, r=1.8)
    h = 0.06
    c.polygon([(2.25 - h, 3.75 - h), (2.25 + h, 3.75 - h), (2.25 + h, 3.75 + h), (2.25 - h, 3.75 + h)], fill="accent", color="accent", width=0.4)
    c.label((2.3, 3.82), r"(\frac94, \frac{15}{4})", pos="above right", size="footnotesize")
    c.label((-0.03, 4.93), "(0, 5)", pos="below left", size="footnotesize")
    c.label((2.95, 2.95), "(3, 3)", pos="below left", size="footnotesize")
    c.label((4.65, line(2, 3, 15.75, 4.6) + 0.05), "15.75", pos="right", size="footnotesize")
    c.label((4.65, line(2, 3, 15, 4.6) - 0.08), "15", pos="right", size="footnotesize", color="accent")
