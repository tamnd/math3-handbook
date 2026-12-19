"""S17, Chapter 2, fig:tr-hstretch (03-tr-stretch.md).

The broken line f on [-3, 3] (solid), f(2x) on [-1.5, 1.5] (dashed) and f(x/2) on [-6, 6] (dotted).
"""
from mhb.figlib import FULL, figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

K = [(-3, 1), (-1, 3), (1, 0), (3, 2)]
N = [(x / 2, y) for x, y in K]
W = [(2 * x, y) for x, y in K]
assert N[0][0] == -1.5 and W[-1][0] == 6


@figure("s17-tr-hstretch", size=(FULL, 2.3), alt="The broken line of the chapter, a dashed copy half as wide between -1.5 and 1.5, and a dotted copy twice as wide between -6 and 6; all three pass through (0, 1.5) on the y-axis.")
def hstretch(a):
    _n = len(a.items)
    a.axes(-6.5, 6.5, -0.5, 3.8, xticks=[-6, -3, -1.5, 1.5, 3, 6], yticks=[1, 2, 3], grid=True)
    halo_ticks(a, _n)
    a.polyline(K, color="ink", width=1.2)
    a.polyline(N, color="accent", width=1.2, dash="dashed")
    a.polyline(W, color="accent", width=1.2, dash="dotted")
    a.point((0, 1.5), color="ink")
    a.label((-0.5, 3), "f(2x)", pos="above", size="footnotesize", color="accent")
    a.label((-1, 3), "f(x)", pos="above left", size="footnotesize")
    a.label((-2, 3), "f(\\tfrac x2)", pos="above left", size="footnotesize", color="accent")
