"""S15, Chapter 10, fig:mm-values (01-mm-values.md).

(a) An upward parabola y = (x - 1)^2 + 1 with its vertex as the lowest point and the dashed line y = k = 1 below the
graph; an arrow shows that the graph rises with no upper limit. (b) A downward parabola y = -(x - 1)^2 + 3 with its
vertex as the highest point and the dashed line y = 3.
"""
from math import sqrt

from mhb.figlib import FULL, figure


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-mm-values", size=(FULL, 2.2), panels=2, share=True, aspect="auto", alt="Two panels. In the first, an upward parabola with its lowest point marked and a dashed horizontal line through that point; upward arrows at both ends. In the second, a downward parabola with its highest point marked and a dashed horizontal line through it; downward arrows at both ends.")
def values(p, q):
    for panel in (p, q):
        halo_axes(panel, -1.6, 3.6, -1.2, 4.6, xticks=[1, 2, 3], yticks=[1, 2, 3, 4], grid=True)
    m = sqrt(3.4)
    p.segment((-1.4, 1), (3.4, 1), color="muted", dash="dashed")
    p.function(lambda x: (x - 1) ** 2 + 1, 1 - m, 1 + m, color="ink")
    p.path([(1 + m - 0.05, 4.25), (1 + m + 0.1, 4.6)], arrow="->", color="ink")
    p.path([(1 - m + 0.05, 4.25), (1 - m - 0.1, 4.6)], arrow="->", color="ink")
    p.point((1, 1), "(h, k)", pos="below", color="accent")
    p.label((3.3, 1), "y = k", pos="above left", size="footnotesize", color="muted")
    p.caption = "$a > 0$: least value $k$"
    m2 = sqrt(4)
    q.segment((-1.4, 3), (3.4, 3), color="muted", dash="dashed")
    q.function(lambda x: -(x - 1) ** 2 + 3, 1 - m2, 1 + m2, color="ink")
    q.path([(1 + m2 - 0.05, -0.8), (1 + m2 + 0.1, -1.15)], arrow="->", color="ink")
    q.path([(1 - m2 + 0.05, -0.8), (1 - m2 - 0.1, -1.15)], arrow="->", color="ink")
    q.point((1, 3), "(h, k)", pos="above", color="accent")
    q.label((3.3, 3), "y = k", pos="below left", size="footnotesize", color="muted")
    q.caption = "$a < 0$: greatest value $k$"
