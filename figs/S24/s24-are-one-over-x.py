"""S24, Chapter 10, fig:are-one-over-x (02-are-sums.md).

The region under y = 1/x from 1 to 2, with the right sum (under the curve) and the left sum (the outlined tops) for
n = 5. The two sums are 0.646 and 0.746, and the area is ln 2 = 0.693.
"""
import math

from mhb.figlib import figure

N = 5
w = 1 / N
L = sum(w / (1 + k * w) for k in range(N))
R = sum(w / (1 + (k + 1) * w) for k in range(N))
assert abs(L - 0.7456) < 1e-3 and abs(R - 0.6456) < 1e-3 and R < math.log(2) < L

ALT = ("Axes with x from 0 to 2.3 and y from 0 to 1.2. The curve y = 1/x falls from (1, 1) to (2, 1/2). The strip "
       "from x = 1 to 2 is cut into five pieces. In each piece a shaded rectangle has the height of the curve at the "
       "right end and lies under the curve, and an outlined rectangle above it has the height at the left end and "
       "sticks out above the curve.")


@figure("s24-are-one-over-x", size=(3.4, 2.0), aspect="auto", alt=ALT)
def one_over_x(c):
    for k in range(N):
        x0, x1 = 1 + k * w, 1 + (k + 1) * w
        c.polygon([(x0, 0), (x1, 0), (x1, 1 / x0), (x0, 1 / x0)], color="muted", width=0.5)
        c.region([(x0, 0), (x1, 0), (x1, 1 / x1), (x0, 1 / x1)], edge="ink", width=0.5)
    c.axes(0, 2.3, 0, 1.2, xticks=[1, 2], yticks=[0.5, 1], over=0.12)
    c.function(lambda x: 1 / x, 0.85, 2.3)
    c.label((2.15, 1 / 2.15), "y = \\frac{1}{x}", pos="above right", size="footnotesize")
