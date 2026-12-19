"""S18, Chapter 8, fig:logl-square (04-logl-pitfalls.md).

(a) y = (log x)^2 and y = 2 log x for 0.05 <= x <= 3: they meet at x = 1. (b) The same for 1 <= x <= 400: they
meet at x = 100, where both are 4.
"""
import math

from mhb.figlib import FULL, figure

SQ = lambda x: math.log10(x) ** 2
TW = lambda x: 2 * math.log10(x)
assert SQ(1) == TW(1) == 0 and abs(SQ(100) - TW(100)) < 1e-12 and SQ(100) == 4
assert SQ(10) < TW(10) and SQ(400) > TW(400) and SQ(0.5) > TW(0.5)


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-logl-square", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt="Left, for x from 0 to 3: the curve (log x) squared comes down to touch 0 at x = 1 and stays small, and the curve 2 log x rises from far below 0; they meet at (1, 0). Right, for x from 1 to 400: 2 log x is above (log x) squared until x = 100, where both are 4, and below it after that.")
def fig(a, b):
    halo_axes(a, 0, 3.1, -2.7, 1.8, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[-2, -1, 1])
    a.function(SQ, 0.05, 3, color="series1")
    a.function(TW, 0.05, 3, color="series2")
    a.point((1, 0), color="ink")
    a.label((0.05, SQ(0.05)), r"(\log x)^2", pos="right", color="series1", size="footnotesize")
    a.label((3, TW(3)), r"2\log x", pos="above left", color="series2", size="footnotesize")
    a.caption = "near $x = 1$"
    halo_axes(b, 0, 410, 0, 7, xlabel="x", ylabel="", xticks=[100, 200, 300, 400], yticks=[2, 4, 6])
    b.function(SQ, 1, 400, color="series1")
    b.function(TW, 1, 400, color="series2")
    b.point((100, 4), color="ink")
    b.segment((100, 0), (100, 4), color="muted", dash="dotted")
    b.label((250, SQ(250)), r"(\log x)^2", pos="above left", color="series1", size="footnotesize")
    b.label((400, TW(400)), r"2\log x", pos="below left", color="series2", size="footnotesize")
    b.caption = "up to $x = 400$"
