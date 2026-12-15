"""S12, Chapter 7, fig:sqr-exists. The graph of y = x^2 for x from 0 to 7.4 and the line at the height 40. The line
meets the curve at one point, and the point lies over a number between 6 and 7 on the x axis: this number is the
square root of 40.

Method: the y axis is drawn at 1/8 of the scale of the x axis, with the labels 0 to 50 in steps of 10. The curve
rises for x >= 0, so the code finds the one crossing by halving the interval from 0 to 8 forty times, and checks
that it is between 6 and 7 and that its square is 40.
"""

from mhb.figlib import WIDE, figure

YS = 1 / 8
A = 40
lo, hi = 0.0, 8.0
for _ in range(40):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if mid * mid < A else (lo, mid)
R = (lo + hi) / 2
assert 6 < R < 7 and abs(R * R - A) < 1e-6


@figure("s12-sqr-exists", size=(WIDE, 2.6), alt="The curve y equals x squared rises from the origin. A dashed horizontal line at the height 40 meets it at one point. A dashed line drops from this point to the x axis between 6 and 7.")
def exists(c):
    c.axes(0, 8, 0, 55 * YS, xticks=range(9), yticks=[k * 10 * YS for k in range(6)],
           yticklabels=[str(10 * k) for k in range(6)], zero="")
    c.function(lambda x: x * x * YS, 0, 7.4)
    c.segment((0, A * YS), (R, A * YS), color="muted", dash="dashed")
    c.segment((R, A * YS), (R, 0), color="muted", dash="dashed")
    c.point((R, A * YS), color="accent")
    c.label((R, 0), r"\sqrt{40}", pos="above right", color="accent", gap=3)
    c.label((7.4, 7.4 * 7.4 * YS), "y = x^2", pos="right")
