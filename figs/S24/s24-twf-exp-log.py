"""S24, Chapter 1, fig:twf-exp-log (02-twf-exp-log.md, prop:twf-mirror).

y = e^x and y = ln x are mirror images in the dashed line y = x. Marked pairs: (0, 1) and (1, 0); (1, e) and (e, 1).
The exponential stays above the x-axis and the logarithm stays to the right of the y-axis.
"""
import math

from mhb.figlib import WIDE, figure

E = math.e
assert math.exp(0) == 1 and math.log(1) == 0 and math.isclose(math.log(E), 1)
assert math.isclose(math.exp(math.log(3.7)), 3.7)

ALT = ("The curve y = e to the x rises from just above the negative x-axis, crosses the y-axis at 1 and climbs "
       "steeply. The curve y = ln x comes up from far below, just right of the y-axis, crosses the x-axis at 1 and "
       "rises slowly. The dashed line y = x lies between them, and each curve is the mirror image of the other in "
       "it. Marked points: (0, 1) and (1, 0), and (1, e) and (e, 1).")


@figure("s24-twf-exp-log", size=(WIDE * 0.75, 2.9), alt=ALT)
def explog(c):
    c.view(-3.4, 4.9, -3.4, 4.9)
    c.axes(-3, 4.4, -3, 4.4, xticks=[-2, -1, 2, 3, 4], yticks=[-2, -1, 2, 3, 4], zero="")
    c.label((0, 0), "0", pos="above left", size="footnotesize")   # off the line y = x
    c.segment((-3, -3), (4, 4), color="muted", dash="dashed", width=0.5)
    c.function(math.exp, -3, math.log(4), color="accent")
    c.function(math.log, math.exp(-3), 4, n=400, color="ink", width=1.0)
    c.point((0, 1), "(0, 1)", pos="above left", size="footnotesize", color="accent")
    c.point((1, 0), color="ink")
    c.label((1, 0), "(1, 0)", pos=-60, size="footnotesize", gap=9)   # clear of the tick label 2
    c.point((1, E), "(1, e)", pos="left", size="footnotesize", color="accent")
    c.point((E, 1), "(e, 1)", pos="below right", size="footnotesize")
    c.label((math.log(4), 4), "y = e^x", pos="right", size="footnotesize", color="accent")
    c.label((4, math.log(4)), r"y = \ln x", pos="below", size="footnotesize")
    c.label((-2.6, -2.6), "y = x", pos="above left", size="footnotesize", color="muted")
