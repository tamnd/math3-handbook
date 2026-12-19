"""S18, Chapter 8, fig:logl-abs (04-logl-pitfalls.md).

y = log(x^2) = 2 log|x| for 0.05 <= |x| <= 6 (two branches), and y = 2 log x for x > 0 drawn thick over the
right branch.
"""
import math

from mhb.figlib import FULL, figure

F = lambda x: math.log10(x * x)
assert all(abs(F(x) - F(-x)) < 1e-12 and abs(F(x) - 2 * math.log10(x)) < 1e-12 for x in (0.3, 2, 5))
assert F(1) == F(-1) == 0


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-logl-abs", size=(FULL * 0.85, 1.8), aspect="auto", alt="A graph with two branches, one on each side of the y-axis, mirror images of each other. Each branch crosses the x-axis at x = 1 or x = -1 and falls steeply near the y-axis. The right branch is drawn thick: it is the graph of 2 log x.")
def fig(c):
    halo_axes(c, -6.2, 6.2, -2.8, 2.2, xlabel="x", ylabel="y", xticks=[-6, -4, -2, -1, 1, 2, 4, 6], yticks=[-2, -1, 1])
    c.function(F, -6, -0.05, color="series1")
    c.function(F, 0.05, 6, color="series1")
    c.function(lambda x: 2 * math.log10(x), 0.05, 6, color="series2", width=2.4)
    c.points([(-1, 0), (1, 0)])
    c.label((-6, F(-6)), r"y = \log(x^2)", pos="above right", color="series1", size="footnotesize")
    c.label((6, F(6)), r"y = 2\log x", pos="above left", color="series2", size="footnotesize")
