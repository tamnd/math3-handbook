"""S18, Chapter 3, fig:rexp-curve (02-rexp-squeeze.md).

y = 2^x for -3 <= x <= 2, with the point (sqrt 2, 2^sqrt 2) ~ (1.414, 2.665) and its coordinates.
"""
import math

from mhb.figlib import FULL, figure

R2 = math.sqrt(2)
Y = 2 ** R2
assert 2.66514 < Y < 2.66515


@figure("s18-rexp-curve", size=(FULL, 2.6), aspect="auto", alt="The smooth rising curve y = 2 to the x for x from -3 to 2, close to the x-axis on the left, through (0, 1) and up to (2, 4). The point at x = the square root of 2, height about 2.665, is marked, with dotted lines to both axes.")
def curve(c):
    c.axes(-3.2, 2.3, 0, 4.4, xticks=[-3, -2, -1, 1, 2], yticks=[1, 2, 3, 4])
    c.function(lambda x: 2 ** x, -3.2, 2.05, n=301, color="accent")
    c.segment((R2, 0), (R2, Y), color="muted", dash="dotted")
    c.segment((0, Y), (R2, Y), color="muted", dash="dotted")
    c.point((R2, Y), color="accent", label=r"\left(\sqrt{2},\ 2^{\sqrt{2}}\right)", pos="above left")
    c.point((0, 1), color="ink")
    c.label((-2.6, 0.9), "y = 2^x", pos="above", color="accent")
