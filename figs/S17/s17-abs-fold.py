"""S17, Chapter 4, fig:abs-fold (02-abs-graphs.md).

(a) y = |x^2 - 4x + 3| (solid) and the arc of x^2 - 4x + 3 below the x-axis (dashed). (b) y = x^2 - 4|x| + 3.
"""
from mhb.figlib import FULL, figure

f = lambda x: x * x - 4 * x + 3
g = lambda x: x * x - 4 * abs(x) + 3
assert f(1) == f(3) == 0 and f(2) == -1 and g(2) == g(-2) == -1 and g(-3) == 0 and g(-1) == 0


@figure("s17-abs-fold", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Left: a parabola whose arc between x = 1 and x = 3 is folded above the x-axis, with a local top at (2, 1); the original arc below the axis is dashed. Right: a W-shaped graph, symmetric in the y-axis, with roots at plus and minus 1 and plus and minus 3 and low points at (plus or minus 2, -1).")
def fold(a, b):
    a.axes(-0.5, 4.5, -1.5, 3.5, xticks=[1, 2, 3, 4], yticks=[-1, 1, 2, 3])
    a.function(lambda x: abs(f(x)), -0.1, 4.05, n=401, color="ink")
    a.function(f, 1, 3, color="accent", dash="dashed")
    a.point((2, 1), "(2, 1)", pos="above", color="accent", size="footnotesize")
    a.caption = "$y = |x^2 - 4x + 3|$"
    b.axes(-4.3, 4.3, -1.5, 3.5, xticks=[-4, -2, 2, 4], yticks=[-1, 1, 2, 3], yticklabels=["-1", "1", "", "3"])
    b.function(g, -4.1, 4.1, n=401, color="ink")
    b.point((-2, -1), color="accent")
    b.point((2, -1), color="accent")
    b.caption = "$y = x^2 - 4|x| + 3$"
