"""S18, Chapter 8, fig:logl-ratio (03-logl-change-base.md).

(a) y = log_2 x and y = log x with dots at x = 0.25, 0.5, 2, 4, 8, 16. (b) The ratios log_2 x / log x at the same
points, all on the line y = 1/log 2 = 3.32; a hollow dot at x = 1, where both heights are 0.
"""
import math

from mhb.figlib import FULL, figure

XS = [0.25, 0.5, 2, 4, 8, 16]
K = 1 / math.log10(2)
assert all(abs(math.log2(x) / math.log10(x) - K) < 1e-9 for x in XS) and round(K, 2) == 3.32


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-logl-ratio", size=(FULL * 0.85, 1.8), panels=2, share=False, aspect="auto", alt="Left: the curves log base 2 of x and log x for x from 0.2 to 16, with dots on both curves at six values of x. Right: six dots at the same values of x, all at the height 3.32 on a dashed horizontal line; a hollow dot at x = 1.")
def fig(a, b):
    halo_axes(a, 0, 17.5, -2.3, 4.3, xlabel="x", ylabel="y", xticks=[1, 4, 8, 12, 16], yticks=[-2, 2, 4])
    a.function(math.log2, 0.2, 16, color="series1")
    a.function(math.log10, 0.2, 16, color="series3")
    for x in XS:
        a.point((x, math.log2(x)), color="series1", r=1.3)
        a.point((x, math.log10(x)), color="series3", r=1.3)
    a.label((10, math.log2(10)), r"\log_2 x", pos="below right", color="series1", size="footnotesize")
    a.label((16, math.log10(16)), r"\log x", pos="below left", color="series3", size="footnotesize")
    a.caption = "two logarithms"
    halo_axes(b, 0, 16.5, 0, 4.3, xlabel="x", ylabel="", xticks=[1, 4, 8, 12, 16], yticks=[1, 2, 3, 4])
    b.segment((0, K), (16.5, K), color="muted", dash="dashed")
    for x in XS:
        b.point((x, math.log2(x) / math.log10(x)), color="series5", r=1.4)
    b.point((1, K), hollow=True)
    b.label((16.5, K), "3.32", pos="above left", color="muted", size="footnotesize", math=False)
    b.caption = r"the ratio $\log_2 x / \log x$"
