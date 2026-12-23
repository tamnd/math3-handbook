"""T3, Chapter 11, fig:anbv-levels. The exponents 1/2, 1/2 + 1/584, 4/7 and 1 on a line, with an enlarged part near 1/2."""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

HALF, ZHANG, SPECIAL = F(1, 2), F(1, 2) + F(1, 584), F(4, 7)
assert HALF < ZHANG < SPECIAL < 1 and abs(float(ZHANG) - 0.50171) < 5e-6
ALT = ("A line from 0 to 1. The part up to 1/2 is thick, the part from 1/2 to 4/7 is thick in another colour, and the rest is "
       "thin and ends at 1. A short line below enlarges the part near 1/2, with the two points 1/2 and 1/2 + 1/584.")


@figure("t3-anbv-levels", size=(FULL, 1.7), aspect="auto", alt=ALT)
def levels(c):
    c.view(-0.03, 1.12, -3.6, 1.7)
    half, special = float(HALF), float(SPECIAL)
    c.arrow((0, 0), (1.07, 0), color="ink", width=0.5)
    c.label((1.07, 0), r"\theta", pos="right", size="footnotesize")
    c.segment((0, 0), (half, 0), color="series1", width=2.4)
    c.segment((half, 0), (special, 0), color="series2", width=2.4)
    for u, name in ((0, "0"), (half, r"\frac12"), (special, r"\frac47"), (1, "1")):
        c.tick((u, 0), (0, 1), length=6)
        c.label((u, 0), name, pos="below left" if u == half else "below right" if u == special else "below", size="footnotesize",
                gap=5)
    c.label((0.25, 0.85), r"\text{all classes, proved}", pos="center", size="footnotesize", gap=0)
    c.label((special, 0.85), r"\text{special cases}", pos="center", size="footnotesize", gap=0)
    c.label((0.84, 0.85), r"\text{conjecture}", pos="center", size="footnotesize", gap=0)
    # the enlarged part: u = 1/2 goes to 0.42 and 1/2 + 1/584 goes to 0.66
    a, b, y = 0.42, 0.66, -2.3
    c.segment((half, -0.05), (0.34, y), color="muted", width=0.4)
    c.segment((half, -0.05), (0.78, y), color="muted", width=0.4)
    c.segment((0.34, y), (0.78, y), color="ink", width=0.5)
    c.segment((0.34, y), (a, y), color="series1", width=2.4)
    c.segment((a, y), (0.78, y), color="series2", width=2.4)
    for u, name in ((a, r"\frac12"), (b, r"\frac12 + \frac{1}{584}")):
        c.tick((u, y), (0, 1), length=6)
        c.label((u, y), name, pos="below", size="footnotesize", gap=5)
