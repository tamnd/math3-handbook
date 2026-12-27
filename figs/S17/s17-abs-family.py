"""S17, Chapter 4, fig:abs-family (02-abs-graphs.md).

y = |x| (solid), y = |x - 3| + 1 (dashed, corner (3, 1)), y = -2|x + 1| + 4 (dotted, corner (-1, 4), roots -3 and 1).
"""
from mhb.figlib import WIDE, figure

g = lambda x: abs(x - 3) + 1
h = lambda x: -2 * abs(x + 1) + 4
assert g(3) == 1 and h(-1) == 4 and h(1) == 0 and h(-3) == 0


@figure("s17-abs-family", size=(WIDE, 2.6), aspect="auto", alt="Three V-shaped graphs: y = |x| with its corner at the origin; a dashed copy with its corner at (3, 1); and a dotted, steeper V upside down, with its corner at (-1, 4), that meets the x-axis at -3 and 1.")
def family(a):
    a.axes(-4.5, 6.5, -2.5, 5, xticks=[-4, -3, -2, -1, 1, 2, 3, 4, 5, 6], yticks=[-2, -1, 1, 2, 3, 4],
           yticklabels=["-2", "-1", "1", "", "3", "4"])
    a.label((0, 2), "2", pos="above right", size="footnotesize", gap=2.6)
    a.function(abs, -4.5, 4.5, n=401, color="ink")
    a.function(g, -0.5, 6.5, n=401, color="accent", dash="dashed")
    a.function(h, -4.2, 2.2, n=401, color="accent", dash="dotted")
    a.point((3, 1), "(3, 1)", pos="below", color="accent", size="footnotesize")
    a.point((-1, 4), "(-1, 4)", pos="above", color="accent", size="footnotesize")
    a.point((-3, 0), color="accent")
    a.point((1, 0), color="accent")
