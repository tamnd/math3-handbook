"""S17, Chapter 7, fig:pdiv-mixed (04-pdiv-fractions.md).

(a) 17 unit squares: three rows of 5 and 2 more, so 17/5 = 3 + 2/5. (b) The same picture for polynomials, drawn
with x = 4: a rectangle x - 1 by x + 1 of area x^2 - 1, and 2 more unit squares on top, so x^2 + 1 = (x - 1)(x + 1) + 2.
"""
from mhb.figlib import FULL, figure

assert 17 == 5 * 3 + 2
X = 4
assert X * X + 1 == (X - 1) * (X + 1) + 2 == 17
for x in range(-5, 6):
    assert x * x + 1 == (x - 1) * (x + 1) + 2


def square(c, x, y, col):
    c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color=col, edge="ink", width=0.5)


@figure("s17-pdiv-mixed", size=(FULL, 2.2), panels=2, alt="Two panels. On the left, three rows of five unit squares and two more marked squares in a fourth row. On the right, a rectangle 3 squares high and 5 squares wide, with the sides marked x minus 1 and x plus 1, and two more marked unit squares on top of it.")
def mixed(a, b):
    for r in range(3):
        for k in range(5):
            square(a, k, r, "light")
    for k in range(2):
        square(a, k, 3, "accent")
    a.brace((5, 0), (0, 0), "5", size="footnotesize")
    a.brace((0, 0), (0, 3), "3", size="footnotesize")
    a.caption = "$17 = 5 \\cdot 3 + 2$"
    for r in range(X - 1):
        for k in range(X + 1):
            square(b, k, r, "light")
    b.polygon([(0, 0), (X + 1, 0), (X + 1, X - 1), (0, X - 1)], color="ink", width=1.0)
    for k in range(2):
        square(b, k, X - 1, "accent")
    b.brace((X + 1, 0), (0, 0), "x + 1", size="footnotesize")
    b.brace((0, 0), (0, X - 1), "x - 1", size="footnotesize")
    b.caption = "$x^2 + 1 = (x - 1)(x + 1) + 2$"
