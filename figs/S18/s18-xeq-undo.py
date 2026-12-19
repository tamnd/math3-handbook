"""S18, Chapter 9, fig:xeq-undo (02-xeq-take-logs.md).

The machine x -> b^x -> a * b^x and its reverse y -> y/a -> log_b(y/a), with the example a = 3, b = 2, y = 50.
"""
import math

from mhb.figlib import FULL, figure

assert abs(3 * 2 ** math.log2(50 / 3) - 50) < 1e-12


@figure("s18-xeq-undo", size=(FULL * 0.9, 1.4), aspect="auto", alt="Two rows of three boxes. Upper row, left to right: x, then b to the x, then a times b to the x; the arrows say: raise b to the power x, multiply by a. Lower row, right to left: y, then y over a, then log base b of y over a; the arrows say: divide by a, take the logarithm to base b.")
def undo(c):
    xs = [0, 4.5, 9]
    HW = 0.85  # half width of a box: narrow boxes leave room for the vi arrow texts
    top = ["x", "b^x", r"a \cdot b^x"]
    bot = [r"\log_b \tfrac{y}{a}", r"\tfrac{y}{a}", "y"]
    for x, t, s in zip(xs, top, bot):
        c.rounded_rect(x - HW, 1.6, x + HW, 2.6, 0.25, color="series1")
        c.label((x, 2.1), t, pos="center", color="series1")
        c.rounded_rect(x - HW, -0.5, x + HW, 0.5, 0.25, color="series2")
        c.label((x, 0), s, pos="center", color="series2")
    c.arrow((HW + 0.1, 2.1), (4.5 - HW - 0.1, 2.1), color="series1")
    c.arrow((4.5 + HW + 0.1, 2.1), (9 - HW - 0.1, 2.1), color="series1")
    c.text((2.25, 2.1), r"raise $b$ to $x$", pos="above", size="footnotesize", color="series1")
    c.text((6.75, 2.1), r"multiply by $a$", pos="above", size="footnotesize", color="series1")
    c.arrow((9 - HW - 0.1, 0), (4.5 + HW + 0.1, 0), color="series2")
    c.arrow((4.5 - HW - 0.1, 0), (HW + 0.1, 0), color="series2")
    c.text((6.75, 0), r"divide by $a$", pos="below", size="footnotesize", color="series2")
    c.text((2.25, 0), r"take $\log_b$", pos="below", size="footnotesize", color="series2")
    c.text((9 + HW + 0.2, 2.1), "compute", pos="right", size="footnotesize", color="series1")
    c.text((9 + HW + 0.2, 0), "solve", pos="right", size="footnotesize", color="series2")
