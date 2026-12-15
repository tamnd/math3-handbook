"""S18, Chapter 9, fig:xeq-methods (05-xeq-inequalities.md).

Which method for which form: four rows, each a typical equation and the method of the section that solves it.
"""
from mhb.figlib import FULL, figure

ROWS = [
    (r"4^{x+1} = 8^x", "write one base, compare exponents"),
    (r"3 \cdot 2^x = 50", r"divide by $a$, take $\log_b$"),
    (r"4^x - 6 \cdot 2^x + 8 = 0", r"put $u = 2^x$, keep $u > 0$"),
    (r"\log_2 x + \log_2(x - 2) = 3", "domain first, check the roots"),
]
assert 4 ** 3 == 8 ** 2 and 4 ** 1 - 6 * 2 + 8 == 0
assert len(ROWS) == 4


@figure("s18-xeq-methods", size=(FULL * 0.85, 2.0), aspect="auto", alt="Four rows, each with an equation on the left, an arrow, and a method on the right. 4 to the x plus 1 equals 8 to the x: write one base and compare the exponents. 3 times 2 to the x equals 50: divide by a and take the logarithm to base b. 4 to the x minus 6 times 2 to the x plus 8 equals 0: put u = 2 to the x and keep u positive. log base 2 of x plus log base 2 of x minus 2 equals 3: find the domain first and check the roots.")
def methods(c):
    for i, (eq, how) in enumerate(ROWS):
        y = 3 * (3 - i)
        c.rounded_rect(0, y - 1.1, 9, y + 1.1, 0.4, color="series1")
        c.label((4.5, y), eq, pos="center", color="series1")
        c.arrow((9.4, y), (11.6, y), color="muted")
        c.rounded_rect(12, y - 1.1, 23, y + 1.1, 0.4, color="series2")
        c.text((17.5, y), how, pos="center", color="series2", size="small")
        c.text((23.4, y), rf"\S{i + 1}", pos="right", color="muted", size="footnotesize")
