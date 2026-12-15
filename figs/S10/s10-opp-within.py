"""S10, Chapter 2, fig:opp-within. The numbers whose absolute value is 3 or less: all the points from -3 to 3, a
thick segment with its two ends filled."""

from mhb.figlib import FULL, figure
from _s10 import signed_line

U = 0.5
D = 3


@figure("s10-opp-within", size=(FULL, 1.2), alt="A number line from -5 to 5 with a thick segment from -3 to 3 and filled dots at both ends.")
def within(c):
    X = signed_line(c, -5, 5, unit=U)
    c.path([(X(-D), 0), (X(D), 0)], color="accent", width=3.0)
    for v in (-D, D):
        c.point((X(v), 0), color="accent", r=2.8)
    c.label((X(0), 0.15), r"\lvert x \rvert \le 3", pos="above", size="small", gap=2)
