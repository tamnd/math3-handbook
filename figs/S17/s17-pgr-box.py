"""S17, Chapter 10, fig:pgr-box (05-pgr-from-graph.md).

V(x) = 4x(15 - x)(10 - x) on [0, 10] and V = 1000 (dotted); they meet at 10 - 5 sqrt 2 and 5.
"""
import math

from mhb.figlib import figure

V = lambda x: 4 * x * (15 - x) * (10 - x)
r = 10 - 5 * math.sqrt(2)
assert abs(V(r) - 1000) < 1e-9 and V(5) == 1000 and abs(r - 2.93) < 0.01


@figure("s17-pgr-box", size=(4.0, 2.9), aspect="auto", alt="The graph of the volume V for x from 0 to 10 rises from 0 to a top of about 1056 and falls back to 0. A dotted horizontal line V = 1000 cuts the graph at x about 2.93 and at x = 5; between these two cuts the graph lies above the line.")
def box(a):
    a.axes(0, 10.6, 0, 1150, xticks=[2, 4, 5, 6, 8, 10], yticks=[500, 1000], ylabel="V")
    a.segment((0, 1000), (10.4, 1000), color="muted", dash="dotted")
    a.function(V, 0, 10, color="accent")
    a.point((r, 1000), "2.93", pos="above left", size="footnotesize")
    a.point((5, 1000), "5", pos="above right", size="footnotesize")
