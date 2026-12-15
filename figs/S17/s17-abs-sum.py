"""S17, Chapter 4, fig:abs-sum (03-abs-equations.md).

y = |x - 1| + |x + 2|, flat at 3 on [-2, 1]; the line y = 5 meets it at x = -3 and x = 2.
"""
from mhb.figlib import WIDE, figure

s = lambda x: abs(x - 1) + abs(x + 2)
assert s(-3) == s(2) == 5 and all(s(x) == 3 for x in [-2, -1, 0, 0.5, 1])


@figure("s17-abs-sum", size=(WIDE, 2.4), aspect="auto", alt="A graph shaped like a bowl with a flat bottom at height 3 between x = -2 and x = 1, falling with slope -2 on the left and rising with slope 2 on the right. A dashed horizontal line at height 5 meets it at x = -3 and x = 2.")
def sumfig(a):
    a.axes(-4.5, 3.5, -0.5, 7, xticks=[-4, -3, -2, -1, 1, 2, 3], yticks=[1, 2, 3, 4, 5, 6])
    a.function(s, -4.4, 3.4, n=401, color="ink")
    a.segment((-4.4, 5), (3.4, 5), color="accent", dash="dashed")
    a.point((-3, 5), "(-3, 5)", pos="below left", color="accent", size="footnotesize")
    a.point((2, 5), "(2, 5)", pos="below right", color="accent", size="footnotesize")
    a.point((-2, 3), color="ink")
    a.point((1, 3), color="ink")
