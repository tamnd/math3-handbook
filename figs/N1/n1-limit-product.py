"""N1, Chapter 2, fig:seq-limit-product. The estimate behind the product rule for limits.

The rectangle with sides a_n = 2.3 and b_n = 1.7 against the rectangle with sides a = 2 and b = 1.5. The difference
of the areas, a_n b_n - a b = 0.91, splits into the strip a_n (b_n - b) = 0.46 along the top and the strip
b (a_n - a) = 0.45 along the right side. When a_n is near a and b_n is near b, both strips are thin. The method: the
program checks the identity a_n b_n - a b = a_n (b_n - b) + b (a_n - a) with exact decimals.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

A, B, AN, BN = F(2), F(3, 2), F(23, 10), F(17, 10)
assert AN * BN - A * B == AN * (BN - B) + B * (AN - A) == F(91, 100)
assert AN * (BN - B) == F(46, 100) and B * (AN - A) == F(45, 100)
a, b, an, bn = (float(t) for t in (A, B, AN, BN))

ALT = ("A rectangle of width a = 2 and height b = 1.5, shaded grey and labelled ab, inside a larger rectangle of "
       "width a_n = 2.3 and height b_n = 1.7. The extra area is two strips in colour: one along the top, of width "
       "2.3 and height 0.2, labelled a_n times (b_n - b); one along the right side, of width 0.3 and height 1.5, "
       "labelled b times (a_n - a).")


@figure("n1-limit-product", size=(FULL * 0.62, 2.3), alt=ALT)
def product(c):
    c.region([(0, 0), (a, 0), (a, b), (0, b)], color="muted")
    c.region([(0, b), (an, b), (an, bn), (0, bn)], color="accent", k=0.35)
    c.region([(a, 0), (an, 0), (an, b), (a, b)], color="accent", k=0.6)
    c.path([(0, 0), (an, 0), (an, bn), (0, bn)], closed=True, color="ink", width=style.VECTOR)
    c.path([(a, 0), (a, b), (0, b)], color="ink", width=style.CTRL)
    c.label((a / 2, b / 2), "ab", size="small")
    c.label((an / 2, (b + bn) / 2), "a_n (b_n - b)", pos="above", size="footnotesize", gap=7)
    c.label((an, b / 2), "b (a_n - a)", pos="right", size="footnotesize", gap=3)
    c.brace((a, -0.08), (0, -0.08), "a", size="footnotesize")
    c.brace((-0.08, 0), (-0.08, b), "b", size="footnotesize")
    c.brace((an, -0.42), (0, -0.42), "a_n", size="footnotesize")
    c.brace((-0.42, 0), (-0.42, bn), "b_n", size="footnotesize")
