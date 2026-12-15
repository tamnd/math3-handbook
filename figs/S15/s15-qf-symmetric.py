"""S15, Chapter 8, fig:qf-symmetric (02-qf-discriminant.md).

A number line without numbers. The centre -b/2a is marked, and the two roots lie on the two sides at the same
distance sqrt(D)/2|a|, shown by two braces.
"""
from mhb.figlib import WIDE, figure

R = 2.0


@figure("s15-qf-symmetric", size=(WIDE, 1.1), alt="A horizontal number line. A point in the middle is labelled minus b over 2a. Two points at equal distances on its left and right are labelled x2 and x1. Braces above the line show that both distances are the root of D over 2 times the absolute value of a.")
def symmetric(c):
    c.path([(-3.2, 0), (3.2, 0)], arrow="<->")
    c.point((0, 0), r"-\frac{b}{2a}", pos="below", color="ink")
    c.point((-R, 0), r"x_2", pos="below", color="accent")
    c.point((R, 0), r"x_1", pos="below", color="accent")
    c.brace((-R, 0.12), (-0.03, 0.12), r"\frac{\sqrt{D}}{2\lvert a\rvert}", size="footnotesize")
    c.brace((0.03, 0.12), (R, 0.12), r"\frac{\sqrt{D}}{2\lvert a\rvert}", size="footnotesize")
