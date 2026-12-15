"""S9, Chapter 11, fig:ivp-tests. Three tables, each with a third row that tests it: (a) y / x is 3 in each column,
so y is proportional to x; (b) x times y is 36 in each column, so y is inversely proportional to x; (c) neither row
is constant. The test rows are computed."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import ratio_table

A = [(1, 3), (2, 6), (4, 12)]
B = [(2, 18), (3, 12), (6, 6)]
C = [(1, 9), (2, 7), (4, 3)]


@figure("s9-ivp-tests", size=(FULL, 1.6), panels=3, share=True, alt="Three tables of x and y with a test row. In the first, y divided by x is 3 each time. In the second, x times y is 36 each time. In the third, neither test gives one number.")
def tests(a, b, c):
    ratio_table(a, ["x", "y", "y ÷ x"], [(x, y, Fraction(y, x)) for x, y in A], cell=(0.75, 0.55), name_w=1.15,
                check=False, marked=())
    assert len({Fraction(y, x) for x, y in A}) == 1
    a.caption = "proportional"
    ratio_table(b, ["x", "y", "x × y"], [(x, y, x * y) for x, y in B], cell=(0.75, 0.55), name_w=1.15, check=False)
    assert len({x * y for x, y in B}) == 1
    b.caption = "inversely proportional"
    ratio_table(c, ["x", "y", "x × y"], [(x, y, x * y) for x, y in C], cell=(0.75, 0.55), name_w=1.15, check=False)
    assert len({x * y for x, y in C}) > 1 and len({Fraction(y, x) for x, y in C}) > 1
    c.caption = "neither"
