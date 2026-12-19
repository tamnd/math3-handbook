"""S17, Chapter 2, fig:tr-shape (01-tr-up-down.md).

The broken line f through (-3, 1), (-1, 3), (1, 0), (3, 2) (solid), and y = f(x) + 2 (dashed).
"""
from mhb.figlib import WIDE, figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

K = [(-3, 1), (-1, 3), (1, 0), (3, 2)]
UP = [(x, y + 2) for x, y in K]
assert UP == [(-3, 3), (-1, 5), (1, 2), (3, 4)]


@figure("s17-tr-shape", size=(WIDE, 2.6), alt="A broken line of three segments: up from (-3, 1) to (-1, 3), down to (1, 0), up to (3, 2). A dashed copy lies two units higher.")
def shape(a):
    _n = len(a.items)
    a.axes(-4, 4, -0.5, 5.6, xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 2, 3, 4, 5], grid=True)
    halo_ticks(a, _n)
    a.polyline(K, color="ink", width=1.2)
    a.polyline(UP, color="accent", width=1.2, dash="dashed")
    for p in K:
        a.point(p, color="ink")
    a.label((-1, 3), "(-1, 3)", pos="above", size="footnotesize")
    a.label((3, 2), "y = f(x)", pos="right", size="footnotesize")
    a.label((3, 4), "y = f(x) + 2", pos="right", size="footnotesize", color="accent")
