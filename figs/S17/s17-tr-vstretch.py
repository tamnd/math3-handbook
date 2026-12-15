"""S17, Chapter 2, fig:tr-vstretch (03-tr-stretch.md).

The broken line f (solid), 2f (dashed) and f/2 (dotted). Ranges [0, 3], [0, 6], [0, 1.5].
"""
from mhb.figlib import WIDE, figure

K = [(-3, 1), (-1, 3), (1, 0), (3, 2)]
T = [(x, 2 * y) for x, y in K]
H = [(x, y / 2) for x, y in K]
assert max(y for _, y in T) == 6 and max(y for _, y in H) == 1.5


@figure("s17-tr-vstretch", size=(WIDE, 2.8), alt="The broken line of the chapter, a dashed copy twice as tall and a dotted copy half as tall; all three pass through (1, 0) on the x-axis.")
def vstretch(a):
    a.axes(-4, 4, -0.5, 6.4, xticks=[-3, -1, 1, 3], yticks=[1, 2, 3, 4, 5, 6], grid=True)
    a.polyline(K, color="ink", width=1.2)
    a.polyline(T, color="accent", width=1.2, dash="dashed")
    a.polyline(H, color="accent", width=1.2, dash="dotted")
    a.point((1, 0), color="ink")
    a.label((3, 4), "2f(x)", pos="right", size="footnotesize", color="accent")
    a.label((3, 2), "f(x)", pos="right", size="footnotesize")
    a.label((3, 1), "\\tfrac12 f(x)", pos="right", size="footnotesize", color="accent")
