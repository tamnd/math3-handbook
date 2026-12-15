"""S18, Chapter 9, fig:xeq-ineq-bases (05-xeq-inequalities.md).

(a) 2^(x-1) > 8 for x > 4. (b) (1/3)^x >= 9 for x <= -2. The solution sets are drawn on the x-axis.
"""
import math

from mhb.figlib import FULL, figure

assert 2 ** (4 - 1) == 8 and abs((1 / 3) ** -2 - 9) < 1e-12
YM = 14


@figure("s18-xeq-ineq-bases", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt="Two graphs. Left: the rising curve y = 2 to the x minus 1 crosses the dashed line y = 8 at x = 4; the part of the x-axis to the right of 4 is marked, with a hollow dot at 4. Right: the falling curve y = one third to the x crosses the dashed line y = 9 at x = -2; the part of the x-axis to the left of -2 is marked, with a filled dot at -2.")
def ineq_bases(a, b):
    a.axes(-1, 5.6, 0, YM, xticks=[2, 4], yticks=())
    xe = 1 + math.log2(YM)
    a.function(lambda x: 2 ** (x - 1), -1, xe, n=201, color="series1")
    a.segment((-1, 8), (5.6, 8), color="muted", dash="dashed")
    a.label((-1, 8), "y = 8", pos="above right", color="muted", size="footnotesize")
    a.segment((4, 0), (4, 8), color="light", dash="dotted")
    a.path([(4, 0), (5.6, 0)], color="series2", width=2.2)
    a.point((4, 0), color="series2", hollow=True)
    a.label((xe, YM), "2^{x-1}", pos="left", color="series1")
    a.caption = "base $2 > 1$: $x > 4$"
    b.axes(-3.6, 1.5, 0, YM, xticks=[-2, -1, 1], yticks=())
    xs = -math.log(YM, 3)
    b.function(lambda x: 3 ** -x, xs, 1.5, n=201, color="series1")
    b.segment((-3.6, 9), (1.5, 9), color="muted", dash="dashed")
    b.label((1.5, 9), "y = 9", pos="above left", color="muted", size="footnotesize")
    b.segment((-2, 0), (-2, 9), color="light", dash="dotted")
    b.path([(-3.6, 0), (-2, 0)], color="series2", width=2.2)
    b.point((-2, 0), color="series2")
    b.label((xs, YM), r"\left(\tfrac13\right)^x", pos="right", color="series1")
    b.caption = r"base $\tfrac13 < 1$: $x \le -2$"
