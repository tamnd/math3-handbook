"""S18, Chapter 3, fig:rexp-zoom (02-rexp-squeeze.md).

(a) y = 2^x near x = sqrt 2 with the box [1.4, 1.5] x [2^1.4, 2^1.5]. (b) A zoom into that box, with the smaller box
[1.41, 1.42] x [2^1.41, 2^1.42] inside it.
"""
import math

from mhb.figlib import FULL, figure

R2 = math.sqrt(2)
Y = 2 ** R2
B1 = (1.4, 1.5, 2 ** 1.4, 2 ** 1.5)
B2 = (1.41, 1.42, 2 ** 1.41, 2 ** 1.42)
assert B1[0] < B2[0] < R2 < B2[1] < B1[1] and B1[2] < B2[2] < Y < B2[3] < B1[3]


def box(c, b, col, dash):
    x0, x1, y0, y1 = b
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=col, dash=dash)


@figure("s18-rexp-zoom", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt="Left: the curve y = 2 to the x for x from 1.2 to 1.7, with a dashed box whose corners are the points of the curve at x = 1.4 and x = 1.5; a dashed line at the square root of 2 passes through the box. Right: a zoom into the box. The curve crosses it from corner to corner, and the points at x = 1.41 and 1.42 make a much smaller box around the line at the square root of 2.")
def zoom(a, b):
    a.axes(1.2, 1.7, 2.2, 3.3, origin=(1.2, 2.2), zero="", over=0.04, xticks=[1.3, 1.4, 1.5, 1.6], yticks=[2.4, 2.6, 2.8, 3.0, 3.2])
    a.function(lambda x: 2 ** x, 1.2, 1.7, n=101, color="muted")
    box(a, B1, "accent", "dashed")
    a.segment((R2, 2.2), (R2, 3.25), color="muted", dash="dotted")
    a.label((R2, 3.25), r"\sqrt{2}", pos="above", color="muted")
    a.points([(B1[0], B1[2]), (B1[1], B1[3])], color="accent")
    a.caption = "$1.4 < \\sqrt{2} < 1.5$"
    b.axes(1.395, 1.505, 2.62, 2.85, origin=(1.395, 2.62), zero="", over=0.008, xticks=[1.4, 1.42, 1.44, 1.46, 1.48, 1.5],
           yticks=[2.65, 2.7, 2.75, 2.8])
    b.function(lambda x: 2 ** x, 1.395, 1.505, n=101, color="muted")
    box(b, B1, "accent", "dashed")
    box(b, B2, "accent", "solid")
    b.segment((R2, 2.62), (R2, 2.835), color="muted", dash="dotted")
    b.points([(B2[0], B2[2]), (B2[1], B2[3])], color="accent")
    b.caption = "$1.41 < \\sqrt{2} < 1.42$"
