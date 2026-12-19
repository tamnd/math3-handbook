"""S12, Chapter 7, fig:sqr-cube-graph. The graph of y = x^3 for x from -2.2 to 2.2 with the lines y = 8 and y = -8.
Each line meets the curve at one point: x = 2 and x = -2. So 8 and -8 each have one cube root.

Method: the y axis is drawn at 1/4 of the scale of the x axis. The code checks that the curve rises (the values at
the sample points increase) and that the only crossings among the tenths from -2.2 to 2.2 are at x = 2 for 8 and
x = -2 for -8.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure

YS = 0.25
XS = [F(k, 10) for k in range(-22, 23)]
vals = [x ** 3 for x in XS]
assert all(u < v for u, v in zip(vals, vals[1:]))
assert [x for x in XS if x ** 3 == 8] == [2] and [x for x in XS if x ** 3 == -8] == [-2]


@figure("s12-sqr-cube-graph", size=(WIDE, 2.6), alt="The curve y equals x cubed rises from the lower left to the upper right through the origin. A dashed line at the height 8 meets it once at x equals 2, and a dashed line at the height minus 8 meets it once at x equals minus 2.")
def cubegraph(c):
    n0 = len(c.items)
    c.axes(-3, 3, -11 * YS, 11 * YS, xticks=[-2, 2], yticks=[k * 4 * YS for k in range(-2, 3)],
           yticklabels=[str(4 * k) for k in range(-2, 3)], zero="")
    for it in c.items[n0:]:  # the dashed lines y = 8 and y = -8 run through the numbers 8 and -8: a halo
        if it["kind"] == "label":
            it["halo"] = True
    c.function(lambda x: x ** 3 * YS, -2.2, 2.2)
    for v in (8, -8):
        r = 2 if v > 0 else -2
        c.segment((-3, v * YS), (3, v * YS), color="accent", dash="dashed")
        c.point((r, v * YS), color="accent")
        c.segment((r, v * YS), (r, 0), color="muted", dash="dotted")
    c.label((3, 8 * YS), "y = 8", pos="above left", color="accent")
    c.label((3, -8 * YS), "y = -8", pos="below left", color="accent")
    c.label((2.2, 2.2 ** 3 * YS), "y = x^3", pos="right")
