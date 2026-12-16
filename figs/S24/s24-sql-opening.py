"""S24, Chapter 8, fig:sql-opening (index.md).

The calculator game: start with x_0 = 1 and press the cosine key (in radians) again and again, so that
x_{n+1} = cos x_n. The dots (n, x_n) for n = 0, ..., 24 jump above and below the dashed line y = 0.739085..., the one
number with cos x = x, and close in on it.
"""
import math

from mhb.figlib import WIDE, figure

XS = [1.0]
for _ in range(24):
    XS.append(math.cos(XS[-1]))
L = 0.7390851332151607
assert abs(math.cos(L) - L) < 1e-15
assert abs(XS[1] - 0.5403) < 1e-4 and abs(XS[2] - 0.8576) < 1e-4
assert abs(XS[24] - L) < 1e-4
assert all((XS[n] - L) * (XS[n + 1] - L) < 0 for n in range(24))  # the dots jump across the line

ALT = ("Axes with n from 0 to 24 and the height from 0 to 1. Dots at the heights 1, 0.54, 0.86, 0.65, 0.79, 0.70 "
       "and so on, alternately above and below a dashed horizontal line at the height 0.739. The jumps become "
       "smaller, and after about fifteen steps the dots sit on the line.")


@figure("s24-sql-opening", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 25, 0, 1.05, xlabel="n", ylabel="x_n", xticks=[5, 10, 15, 20], yticks=[0.5, 1], over=0.25)
    c.segment((0, L), (25, L), color="muted", dash="dashed")
    c.label((25, L), "0.739\\ldots", pos="above left", size="footnotesize", color="muted")
    for n, x in enumerate(XS):
        c.point((n, x), color="accent", r=1.8)
