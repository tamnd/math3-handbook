"""S24, Chapter 3, fig:ieq-abs-band (02-ieq-absolute.md).

The V-shaped graph of y = |2x - 3| with its tip at (3/2, 0), and the line y = 5. The graph is at most 5 exactly for
-1 <= x <= 4, the thick closed interval on the x-axis.
"""
from mhb.figlib import WIDE, figure

f = lambda x: abs(2 * x - 3)
assert f(-1) == 5 and f(4) == 5 and f(1.5) == 0
assert all((f(x / 4) <= 5) == (-1 <= x / 4 <= 4) for x in range(-12, 25))

ALT = ("Axes with x from minus 2 to 5 and y from 0 to 7. The graph of y = |2x - 3| is a V with its tip at (3/2, 0). "
       "A dashed horizontal line y = 5 meets the V at (minus 1, 5) and (4, 5); dashed grey lines drop from these points "
       "to the x-axis. The x-axis is thick from minus 1 to 4, with filled dots at both ends.")


@figure("s24-ieq-abs-band", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def abs_band(c):
    c.axes(-2.2, 5.7, 0, 7.5, xticks=[-2, -1, 1, 1.5, 2, 3, 4, 5],
           xticklabels=["-2", "-1", "1", r"\tfrac32", "2", "3", "4", "5"], yticks=[5], yticklabels=[""])
    c.label((0, 5), "5", pos="above left", size="footnotesize", gap=2.6)   # above the dashed line y = 5
    c.region([(-1, 0), (4, 0), (4, 5), (-1, 5)], color="accent", k=0.88)
    c.function(f, -2, 5, n=200)
    c.segment((-2.2, 5), (5.2, 5), color="ink", dash="dashed")
    c.helper((-1, 0), (-1, 5))
    c.helper((4, 0), (4, 5))
    c.segment((0, 0), (0, 5), color="ink", width=0.5)   # the y axis again, over the tinted band
    c.segment((-1, 0), (4, 0), color="accent", width=2.4)
    for x in (-1, 4):
        c.point((x, 0), color="accent", r=2.4)
        c.point((x, 5), color="accent")
    c.label((5.0, 7.0), r"y = |2x - 3|", pos="above left", size="footnotesize")   # off the line end
    c.label((5.2, 5), r"y = 5", pos="above left", size="footnotesize")
