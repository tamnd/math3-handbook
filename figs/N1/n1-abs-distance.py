"""N1, Chapter 1, fig:reals-abs-distance. Absolute value as a distance on the number line.

(a) The points -2 and 3 and the segment between them, of length |-2 - 3| = 5. (b) The points x with |x - 1| < 2,
which fill the open interval from -1 to 3. The method: the program computes both distances and checks the interval
against the inequality at many sample points.
"""

from mhb.figlib import FULL, figure, style

X, Y = -2, 3
assert abs(X - Y) == abs(Y - X) == 5
C, R = 1, 2
SAMPLES = [k / 10 for k in range(-40, 61)]
assert all((abs(t - C) < R) == (C - R < t < C + R) for t in SAMPLES)

ALT = ("Two number lines. On the first, the points -2 and 3 are joined by a thick segment with a brace that reads "
       "5. On the second, the open interval from -1 to 3 is drawn thick with open circles at its ends, the centre 1 "
       "is marked, and two braces of length 2 go from the centre to the ends.")


@figure("n1-abs-distance", size=(FULL, 1.4), panels=2, alt=ALT)
def abs_distance(a, b):
    a.number_line(-3, 4)
    a.path([(X, 0), (Y, 0)], color="accent", width=style.CURVE * 1.6)
    a.point((X, 0), "x", pos="above", color="accent")
    a.point((Y, 0), "y", pos="above", color="accent")
    a.brace((Y, -0.7), (X, -0.7), r"\lvert x - y \rvert = 5")
    a.caption = r"$x = -2$, $y = 3$"
    b.number_line(-2, 4)
    b.path([(C - R, 0), (C + R, 0)], color="accent", width=style.CURVE * 1.6)
    b.point((C - R, 0), color="accent", hollow=True, r=2.2)
    b.point((C + R, 0), color="accent", hollow=True, r=2.2)
    b.point((C, 0), "c", pos="above")
    b.brace((C - R, 0.6), (C, 0.6), "2")
    b.brace((C, 0.6), (C + R, 0.6), "2")
    b.caption = r"$\lvert x - 1 \rvert < 2$"
