"""S3, Chapter 3, fig:tab-fives. (a) A clock with the minute hand at 4, and the minutes 5, 10, ..., 60 written outside the face; (b) 6 bars of 5 squares, put together in 3 rows of two bars, so they make 3 tens.

Method: (a) clock() of the kit at 3:20, with the minutes as labels on a circle outside the face; (b) squares() of the kit, one bar of 5 in the first fill and the next in white, so each row of ten shows its two fives. The code checks 4 x 5 = 20 and 30 squares.
"""
import math

from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import check, clock, squares

U = 0.36


ALT = ("(a) minutes: a clock with the numbers 1 to 12; outside it, in colour, the minutes 5, 10, 15 and so on up to "
       "60 at the 12. The long hand points to the 4 and the short hand is just past the 3. (b) 6 fives, 3 tens: 3 "
       "strips of 10 squares, each with 5 coloured and 5 white, and 10 at the end of each strip.")


@figure("s3-tab-fives", size=(FULL, 2.3), panels=2, ratios=(1, 1.25), alt=ALT)
def fives(a, b):
    kid(a, "normalsize")
    kid(b)
    r = 1.2
    clock(a, 3, 20, r=r, size="footnotesize")
    for k in range(1, 13):
        t = math.pi / 2 - k * math.pi / 6
        a.label((1.3 * r * math.cos(t), 1.3 * r * math.sin(t)), str(5 * k), pos="center", size="footnotesize",
                color="accent")
    check("minutes", 4 * 5, 20)
    a.caption = "minutes"
    n = 0
    for i in range(3):
        squares(b, 1, 5, at=(0.0, -i * 0.6), u=U)
        squares(b, 1, 5, at=(5 * U, -i * 0.6), u=U, fill="white")
        b.label((10 * U + 0.2, -i * 0.6 - U / 2), "10", pos="right")
        n += 10
    check("squares", n, 6 * 5)
    b.caption = "6 fives, 3 tens"
