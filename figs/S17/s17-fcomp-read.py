"""S17, Chapter 5, fig:fcomp-read (01-fcomp-row.md).

(a) f through (0, 1), (2, 3), (4, 2). (b) g through (0, 4), (2, 0), (4, 2). Dashed path: f(0) = 1, then g(1) = 2.
"""
import numpy as np

from mhb.figlib import FULL, figure

FP = [(0, 1), (2, 3), (4, 2)]
GP = [(0, 4), (2, 0), (4, 2)]
f = lambda x: float(np.interp(x, [p[0] for p in FP], [p[1] for p in FP]))
g = lambda x: float(np.interp(x, [p[0] for p in GP], [p[1] for p in GP]))
assert f(0) == 1 and g(1) == 2 and g(f(4)) == 0 and f(g(2)) == 1
assert f(g(0)) == 2 and f(g(4)) == 3 and g(f(2)) == 1 and f(f(0)) == 2 and g(g(1)) == 0


@figure("s17-fcomp-read", size=(FULL, 2.4), panels=2, share=True, aspect="auto", alt="Left: the broken-line graph of f through (0, 1), (2, 3) and (4, 2), with a dashed path from x = 0 up to the point (0, 1). Right: the broken-line graph of g through (0, 4), (2, 0) and (4, 2), with a dashed path from x = 1 up to the point (1, 2) and across to the value 2 on the y-axis.")
def read(a, b):
    for c, pts, name in ((a, FP, "f"), (b, GP, "g")):
        c.axes(-0.5, 4.6, -0.5, 4.6, xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4], grid=True)
        c.polyline(pts, color="ink")
        for p in pts:
            c.point(p, color="ink")
        c.label((3.9, pts[-1][1]), name, pos="above right")
    a.point((0, 1), color="accent")
    a.label((0, 1), "f(0) = 1", pos="below right", color="accent", size="footnotesize")
    b.segment((1, 0), (1, 2), color="accent", dash="dashed")
    b.segment((1, 2), (0, 2), color="accent", dash="dashed")
    b.point((1, 2), "g(1) = 2", pos="right", color="accent", size="footnotesize")
    a.caption = "the graph of $f$"
    b.caption = "the graph of $g$"
