"""C4, Chapter 12, fig:ncvx-slow-escape. The time spent near a saddle grows like the logarithm of 1/delta.

Gradient descent with the step 1/8 on x^2/2 - y^2/2 + y^4/4 starts at (1, delta), at the distance delta from the
stable line y = 0, for delta = 10^-1, ..., 10^-12. The program counts the iterates within 1/2 of the saddle, as
TestSlowEscape in examples/C4/nonconvex does, checks the counts 9, 29, ..., 224 of the Go test, and draws them with the
line log(1/(2 delta))/log(9/8): near the saddle y grows by the factor 9/8 at each step, so about 19.5 more steps are
needed for each factor 10 in delta."""

import math

from _c4ncvx import run
from mhb.figlib import WIDE, figure

GO = (9, 29, 48, 68, 87, 107, 126, 146, 166, 185, 205, 224)
NEAR = [run(1.0, 10.0 ** -j)[1] for j in range(1, 13)]
assert tuple(NEAR) == GO
SLOPE = math.log(10) / math.log(9 / 8)
assert abs(SLOPE - 19.55) < 0.01


def pred(j):
    return math.log(10 ** j / 2) / math.log(9 / 8)


ALT = ("A plot of the number of steps that gradient descent spends within 1/2 of the saddle against log10(1/delta), "
       "where delta is the distance of the start from the stable line, for delta from 10^-1 to 10^-12. The twelve "
       "dots lie on a straight line, rising from 9 steps to 224 steps, a little below the dashed line "
       "log(1/(2 delta))/log(9/8) of the estimate in the text.")


@figure("c4-ncvx-slow-escape", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def escape(c):
    c.view(-1.3, 14.2, -30, 262)
    c.axes(0, 12.6, 0, 240, xlabel=r"\log_{10}(1/\delta)", ylabel="", xticks=[2, 4, 6, 8, 10, 12],
           yticks=[50, 100, 150, 200], over=0.4)
    c.segment((0.5, pred(0.5)), (12.5, pred(12.5)), color="muted", width=0.8, dash="dashed")
    for j, n in enumerate(NEAR, start=1):
        c.point((j, n), color="accent", r=1.6)
    c.label((12.5, pred(12.5)), r"\log(1/(2\delta))/\log(9/8)", pos="above left", color="muted", size="footnotesize")
    c.label((0, 240), "steps near 0", pos="right", size="footnotesize", math=False)
