"""S24, Chapter 2, fig:nfo-abs-log (04-nfo-transformations.md).

Left: y = |ln x| for x > 0 (solid) and y = ln x where it is negative (dashed), with the corner (1, 0).
Right: y = ln|x| for x != 0, two mirror-image branches.
"""
import math

from mhb.figlib import WIDE, figure

assert all(abs(math.log(abs(-x)) - math.log(abs(x))) < 1e-12 for x in [0.3, 1, 2.5])
assert abs(math.log(0.5)) == math.log(2)

ALT = ("Two graphs. Left: for x between 0 and 1 the dashed logarithm curve comes up from far below, and the solid "
       "curve y = absolute value of ln x is its mirror image above the axis, coming down from far above to a "
       "corner at (1, 0); for x greater than 1 the solid curve follows ln x up. Right: the graph of y = ln of "
       "absolute value of x has two branches, one on each side of the y-axis, each rising away from the axis, mirror "
       "images of each other; it crosses the x-axis at minus 1 and 1.")


@figure("s24-nfo-abs-log", size=(WIDE, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def abs_log(a, b):
    a.view(-0.4, 4.9, -2.6, 2.9)
    a.axes(0, 4.2, -2.3, 2.3, xticks=[1, 2, 3, 4], yticks=[-2, -1, 1, 2], xticklabels=["", "2", "3", "4"])
    a.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)   # clear of the dashed ln x
    a.function(math.log, 0.1, 1, color="ink", dash="dashed")
    a.function(lambda x: abs(math.log(x)), 0.1, 4, n=300)
    a.point((1, 0), color="accent")
    a.label((3.0, math.log(3)), r"y = |\ln x|", pos="above left", size="footnotesize")
    b.view(-4.5, 4.6, -2.6, 2.9)
    b.axes(-4, 4, -2.3, 2.3, xticks=[-3, -1, 1, 3], yticks=[-2, 2], xticklabels=["-3", "", "", "3"],
           yticklabels=["", "2"])
    # The curve crosses the axis at -1 and 1 and runs close to the y axis at -2: set those labels off it.
    b.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=2.6)
    b.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    b.label((0, -2), "-2", pos="left", size="footnotesize", gap=6)
    b.function(lambda x: math.log(abs(x)), 0.1, 4)
    b.function(lambda x: math.log(abs(x)), -4, -0.1)
    b.label((3.0, math.log(3)), r"y = \ln |x|", pos="above left", size="footnotesize")
