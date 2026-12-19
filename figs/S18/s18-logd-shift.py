"""S18, Chapter 7, fig:logd-shift (04-logd-graphs.md).

y = log2 x and y = log2(x - 3) + 1 with the asymptote x = 3. (1, 0), (4, 2) move to (4, 1), (7, 3); the moved graph
crosses the x-axis at 3.5.
"""
import math

from mhb.figlib import FULL, figure


def g(x):
    return math.log2(x - 3) + 1


assert g(4) == 1 and g(7) == 3 and g(3.5) == 0
assert math.log2(1) == 0 and math.log2(4) == 2


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-logd-shift", size=(FULL * 0.85, 2.0), aspect="auto", alt="The curve y = log base 2 of x through (1, 0) and (4, 2), and the moved curve y = log base 2 of (x - 3) + 1 through (4, 1) and (7, 3), which runs down along the dashed vertical line x = 3 and crosses the x-axis at x = 3.5.")
def fig(c):
    halo_axes(c, 0, 10.4, -3, 4.2, xticks=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], yticks=[-2, -1, 1, 2, 3])
    c.function(math.log2, 2 ** -3, 10.2, n=400, color="ink")
    c.function(g, 3 + 2 ** -4, 10.2, n=400, color="accent")
    c.segment((3, -3), (3, 4.2), color="muted", dash="dashed")
    c.label((3, 3.9), "x = 3", pos="left", color="muted", size="footnotesize")
    c.points([(1, 0), (4, 2)], color="ink")
    c.points([(4, 1), (7, 3), (3.5, 0)], color="accent")
    c.label((7, 3), "(7, 3)", pos="above left", color="accent", size="footnotesize")
    c.label((4, 1), "(4, 1)", pos="below right", color="accent", size="footnotesize")
    c.label((4, 2), "(4, 2)", pos="above left", size="footnotesize")
    c.label((1, 0), "(1, 0)", pos="above left", size="footnotesize")
    c.label((10.2, math.log2(10.2)), r"y = \log_2 x", pos="below left", size="footnotesize")
    c.label((10.2, g(10.2)), r"y = \log_2 (x - 3) + 1", pos="above left", color="accent", size="footnotesize")
