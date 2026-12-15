"""S10, front matter, fig:front-two-sides. The two sides of zero: (a) a thermometer at -4 degrees, with the scale
from -10 to 10; (b) the number line from -6 to 6, with the opposites 2 and -2 and 5 and -5 joined by arches over 0.
"""

from mhb.figlib import FULL, figure
from _s10 import mirror, signed_line, thermometer

TEMP = -4


@figure("s10-front-two-sides", size=(FULL, 2.4), panels=2, ratios=(0.45, 1.55), share=False, alt="A thermometer that shows 4 degrees below zero, and a number line from -6 to 6 with arches that join 2 to -2 and 5 to -5 over zero.")
def two_sides(a, b):
    thermometer(a, -10, 10, TEMP, unit=0.17, step=5, mark=(TEMP,))
    a.caption = r"$-4\ ^\circ\text{C}$"
    X = signed_line(b, -6, 6, unit=0.75)
    for v in (2, 5):
        mirror(b, X, v, rise=0.55 if v == 2 else 0.95)
    b.text((X(-3.5), -0.75), "negative numbers", size="footnotesize")
    b.text((X(3.5), -0.75), "positive numbers", size="footnotesize")
    b.caption = "the number line, the same on both sides of 0"
