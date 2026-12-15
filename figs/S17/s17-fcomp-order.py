"""S17, Chapter 5, fig:fcomp-order (02-fcomp-order.md).

y = (x + 3)^2 (solid) and y = x^2 + 3 (dashed); they meet only at (-1, 4).
"""
from mhb.figlib import WIDE, figure

gf = lambda x: (x + 3) ** 2
fg = lambda x: x * x + 3
assert gf(-1) == fg(-1) == 4 and all(gf(x) != fg(x) for x in (-3, -2, 0, 1, 2))


@figure("s17-fcomp-order", size=(WIDE, 2.6), aspect="auto", alt="Two parabolas opening upward. The solid one has its vertex at (-3, 0), and the dashed one has its vertex at (0, 3). They cross at one point, (-1, 4).")
def order(a):
    a.axes(-6, 3, -1, 10, xticks=[-5, -4, -3, -2, -1, 1, 2], yticks=[2, 4, 6])
    a.function(gf, -6, 0.15, color="ink")
    a.function(fg, -2.6, 2.6, color="accent", dash="dashed")
    a.point((-1, 4), "(-1, 4)", pos="left", color="ink", size="footnotesize")
    a.label((-3, 6.5), "y = (x + 3)^2", pos="center", size="footnotesize")
    a.label((0.6, 1.5), "y = x^2 + 3", pos="right", color="accent", size="footnotesize")
