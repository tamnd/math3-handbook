"""S22, Chapter 4, fig:nor-density (01-nor-density.md).

(a) The density curve of a waiting time from 0 to 10 minutes, at the constant height 0.1; the area over [2, 5] is 0.3.
(b) The density curve y = x/2 on [0, 2]; the area to the left of the median sqrt(2) is 1/2.
"""
import math

from mhb.figlib import FULL, figure

from s22_nor_draw import area_under, yaxis

SY = 20

assert abs(0.1 * 10 - 1) < 1e-12 and abs(0.1 * (5 - 2) - 0.3) < 1e-12
assert abs(0.5 * 2 * 1 - 1) < 1e-12
M = math.sqrt(2)
assert abs(M * M / 4 - 0.5) < 1e-12


@figure("s22-nor-density", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt="Two density curves. (a) A horizontal segment at height 0.1 from 0 to 10, with the strip from 2 to 5 shaded. (b) A slanted segment from the origin to the point (2, 1), then down to the axis; the triangle to the left of x = 1.41 is shaded.")
def density(a, b):
    yt, yl = yaxis([0.1], SY)
    a.axes(0, 11, 0, SY * 0.14, xlabel="x", ylabel="y", xticks=[2, 5, 10], yticks=yt, yticklabels=yl)
    area_under(a, lambda x: 0.1, 2, 5, sy=SY)
    a.segment((0, SY * 0.1), (10, SY * 0.1), color="accent", width=1.2)
    a.helper((10, SY * 0.1), (10, 0))
    a.text((3.5, SY * 0.05), "0.3")
    a.caption = "waiting time, minutes"
    b.axes(0, 2.4, 0, 1.2, xlabel="x", ylabel="y", xticks=[1, M, 2], xticklabels=["1", r"\sqrt{2}", "2"],
           yticks=[0.5, 1])
    area_under(b, lambda x: x / 2, 0, M)
    b.segment((0, 0), (2, 1), color="accent", width=1.2)
    b.helper((2, 1), (2, 0))
    b.text((1.0, 0.2), "1/2")
    b.caption = "$y = x/2$"
