"""S24, Chapter 8, fig:sql-cobweb (01-sql-tables.md).

Cobweb pictures of two recursive rules x_{n+1} = g(x_n). From (x_n, x_n) on the line y = x go up or down to the graph
of g, at (x_n, x_{n+1}), and then across to the line again, at (x_{n+1}, x_{n+1}). (a) g(x) = cos x from x_0 = 1: the
path winds inwards around the crossing at 0.739. (b) g(x) = (x + 2/x)/2, Heron's rule for sqrt 2, from x_0 = 3: the
path steps down a staircase to the crossing at sqrt 2 = 1.414..., and after three steps it is too close to see.
"""
import math

from mhb.figlib import WIDE, figure


def web(g, x0, n):
    pts, x = [(x0, 0.0)], x0
    for _ in range(n):
        y = g(x)
        pts += [(x, y), (y, y)]
        x = y
    return pts


H = [3.0]
for _ in range(3):
    H.append((H[-1] + 2 / H[-1]) / 2)
assert abs(H[1] - 11 / 6) < 1e-12 and abs(H[3] - math.sqrt(2)) < 1e-3

ALT = ("Two panels, each with the line y = x and the graph of a function. Panel a: the graph of cos x for x from 0 "
       "to 1.1, with a path that starts at x = 1 on the x-axis, goes up to the graph, across to the line, up to the "
       "graph, and so on, winding inwards in a square spiral to the crossing near 0.74. Panel b: the graph of (x + "
       "2/x)/2 for x from 0.8 to 3.2, with a path from x = 3 that steps down like a staircase between the graph and "
       "the line to the crossing at about 1.41.")


@figure("s24-sql-cobweb", size=(WIDE, 2.4), panels=2, aspect="equal", share=False, alt=ALT)
def cobweb(a, b):
    a.axes(0, 1.15, 0, 1.15, xticks=[0.5], yticks=[0.5, 1])
    a.segment((0, 0), (1.15, 1.15), color="muted")
    a.function(math.cos, 0, 1.15, width=1.4)
    a.path(web(math.cos, 1.0, 9), color="ink", width=0.8)
    a.point((1.0, 0), "x_0", pos="below", size="footnotesize")
    a.caption = r"$x_{n+1} = \cos x_n$"
    g = lambda x: (x + 2 / x) / 2
    b.axes(0, 3.3, 0, 3.3, xticks=[1, 2], yticks=[1, 2, 3])
    b.segment((0, 0), (3.3, 3.3), color="muted")
    b.function(g, 0.75, 3.3, width=1.4)
    b.path(web(g, 3.0, 4), color="ink", width=0.8)
    b.point((3.0, 0), "x_0", pos="below", size="footnotesize")
    b.caption = r"$x_{n+1} = \frac{1}{2}\left(x_n + \frac{2}{x_n}\right)$"
