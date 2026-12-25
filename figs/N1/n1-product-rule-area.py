"""N1, Chapter 7, fig:der-product-rule-area. The product rule as the growth of a rectangle.

A rectangle with the sides f(a) = 3 and g(a) = 2 grows to the sides f(a) + Delta f = 3.8 and g(a) + Delta g = 2.5.
The new area is the old area plus the strips Delta f g(a) and f(a) Delta g and the corner Delta f Delta g. The
program checks the sum.
"""

from mhb.figlib import HALF, figure, style

F0, G0, DF, DG = 3.0, 2.0, 0.8, 0.5
assert abs((F0 + DF) * (G0 + DG) - (F0 * G0 + DF * G0 + F0 * DG + DF * DG)) < 1e-12
X1, Y1 = F0 + DF, G0 + DG


@figure("n1-product-rule-area", size=(HALF * 1.5, 2.3), aspect="equal", alt="A large rectangle with the area f(a) g(a), and next to it a thin strip on the right, a thin strip on top, and a small square in the top right corner, with the area of each strip written in it and the area of the small square written beside it.")
def product_rule_area(c):
    c.region([(0, 0), (F0, 0), (F0, G0), (0, G0)], color="light", k=0.5)
    c.region([(F0, 0), (X1, 0), (X1, G0), (F0, G0)], color="accent", k=0.82)
    c.region([(0, G0), (F0, G0), (F0, Y1), (0, Y1)], color="accent", k=0.82)
    c.region([(F0, G0), (X1, G0), (X1, Y1), (F0, Y1)], color="accent", k=0.5)
    c.polygon([(0, 0), (X1, 0), (X1, Y1), (0, Y1)], color="ink", width=style.VECTOR)
    c.segment((F0, 0), (F0, Y1), color="ink", width=style.CONSTR)
    c.segment((0, G0), (X1, G0), color="ink", width=style.CONSTR)
    c.label((F0 / 2, G0 / 2), "f(a)\\,g(a)", pos="center")
    c.label((F0 + DF / 2, G0 / 2), "\\Delta f\\, g(a)", pos="center", size="footnotesize")
    c.label((F0 / 2, G0 + DG / 2), "f(a)\\,\\Delta g", pos="center", size="footnotesize")
    c.brace((F0, 0), (0, 0), "f(a)", size="footnotesize")
    c.brace((X1, 0), (F0, 0), "\\Delta f", size="footnotesize")
    c.brace((0, 0), (0, G0), "g(a)", size="footnotesize")
    c.brace((0, G0), (0, Y1), "\\Delta g", size="footnotesize")
    c.label((X1, Y1 - DG / 2), "\\Delta f\\,\\Delta g", pos="right", size="footnotesize", gap=4)
