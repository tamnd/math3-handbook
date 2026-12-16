"""S24, Chapter 5, fig:fdx-dish (02-fdx-reflection.md).

A dish 60 cm wide and 9 cm deep. Its cross-section is x^2 = 4fy through (30, 9), so 900 = 36 f and f = 25: the
focus, where the receiver goes, is 25 cm above the bottom of the dish, beyond its rim.
"""
from mhb.figlib import WIDE, figure

f = 30 ** 2 / (4 * 9)
assert f == 25

ALT = ("A shallow parabola from (-30, 9) through the origin to (30, 9), the cross-section of a dish, with the width "
       "60 and the depth 9 marked. The focus F is on the axis at (0, 25), well above the rim, and the receiver is "
       "drawn there on a dashed support.")


@figure("s24-fdx-dish", size=(WIDE, 1.9), aspect="equal", alt=ALT)
def dish(c):
    c.function(lambda x: x * x / (4 * f), -30, 30, width=2.0)
    c.segment((0, 0), (0, 25), color="muted", dash="dashed")
    c.segment((-30, 9), (30, 9), color="muted", dash="dashed")
    c.brace((30, -1.5), (-30, -1.5), "60", size="footnotesize")
    c.brace((31, 9), (31, 0), "9", size="footnotesize")
    c.point((0, 25), "F", pos="left", color="accent")
    c.brace((1, 25), (1, 0), "25", size="footnotesize")
