"""S24, Chapter 3, fig:ieq-sum-distances (02-ieq-absolute.md).

The graph of y = |x - 1| + |x + 3|: it has the value 4 on the whole interval from -3 to 1 (the flat bottom), and rises
with slope 2 on each side. It is at most 6 exactly for -4 <= x <= 2.
"""
from mhb.figlib import WIDE, figure

f = lambda x: abs(x - 1) + abs(x + 3)
assert all(f(x) == 4 for x in (-3, -2, -1, 0, 1))
assert f(-4) == 6 and f(2) == 6 and f(-5) == 8 and f(3) == 8

ALT = ("Axes with x from minus 6 to 4 and y from 0 to 9. The graph of y = |x - 1| + |x + 3| falls with slope "
       "minus 2 down to the point (minus 3, 4), runs flat at height 4 to the point (1, 4), and then rises with slope 2. "
       "A dashed line y = 6 meets it at (minus 4, 6) and (2, 6). The x-axis is thick from minus 4 to 2.")


@figure("s24-ieq-sum-distances", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def sum_distances(c):
    c.axes(-6.2, 4.7, 0, 9.5, xticks=[-5, -4, -3, -2, -1, 1, 2, 3], yticks=[2, 6, 8], yticklabels=["2", "", "8"])
    c.label((0, 6), "6", pos="above left", size="footnotesize", gap=2.6)   # above the dashed line y = 6
    c.function(f, -6, 4, n=201)
    c.segment((-6.2, 6), (4.2, 6), color="ink", dash="dashed")
    c.helper((-4, 0), (-4, 6))
    c.helper((2, 0), (2, 6))
    c.segment((-4, 0), (2, 0), color="accent", width=2.4)
    for p in ((-4, 6), (2, 6), (-3, 4), (1, 4)):
        c.point(p, color="accent")
    c.point((-4, 0), color="accent", r=2.4)
    c.point((2, 0), color="accent", r=2.4)
    c.label((-3, 4), r"(-3, 4)", pos="below right", size="footnotesize")   # clear of the line x = -4
    c.label((1, 4), r"(1, 4)", pos="below right", size="footnotesize")
    c.label((3.0, 8.6), r"y = |x - 1| + |x + 3|", pos="left", size="footnotesize")
