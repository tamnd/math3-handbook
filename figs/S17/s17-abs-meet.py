"""S17, Chapter 4, fig:abs-meet (03-abs-equations.md).

y = |x - 2| (solid), y = 2x - 1 (dashed), common point (1, 1); the dotted line y = x - 2 meets y = 2x - 1 at (-1, -3).
"""
from mhb.figlib import WIDE, figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

assert abs(1 - 2) == 2 * 1 - 1 and (-1) - 2 == 2 * (-1) - 1 == -3 and abs(-1 - 2) != -3


@figure("s17-abs-meet", size=(WIDE, 2.6), aspect="auto", alt="A V-shaped graph with its corner at (2, 0) and a rising dashed line that meets it once, at (1, 1). A dotted extension of the right half of the V goes down to the left and meets the dashed line at (-1, -3), below the V.")
def meet(a):
    _n = len(a.items)
    a.axes(-2.5, 5, -4, 4, xticks=[-2, -1, 1, 2, 3, 4], yticks=[-3, -2, -1, 1, 2, 3])
    halo_ticks(a, _n)
    a.function(lambda x: abs(x - 2), -2, 5, n=401, color="ink")
    a.function(lambda x: 2 * x - 1, -1.4, 2.4, color="accent", dash="dashed")
    a.segment((-1.5, -3.5), (2, 0), color="muted", dash="dotted")
    a.point((1, 1), color="accent")
    a.label((1, 1), "(1, 1)", pos="right", color="accent", size="footnotesize", gap=3.3, halo=True)
    a.point((-1, -3), "(-1, -3)", pos="left", color="muted", hollow=True, size="footnotesize")
