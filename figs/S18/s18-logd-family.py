"""S18, Chapter 7, fig:logd-family (04-logd-graphs.md).

y = log2 x, ln x, log x and log_{1/2} x on 0 < x <= 8. All pass through (1, 0); log_{1/2} x = -log2 x.
"""
import math

from mhb.figlib import FULL, figure

FUNCS = [
    (math.log2, r"\log_2 x", "series1"),
    (math.log, r"\ln x", "series2"),
    (math.log10, r"\log x", "series3"),
    (lambda x: -math.log2(x), r"\log_{1/2} x", "series4"),
]
assert all(abs(f(1)) < 1e-12 for f, _, _ in FUNCS)
assert -math.log2(2.4) < -0.55 - 0.5  # the label of (1, 0) sits above the falling curve
assert math.log2(8) == 3 and abs(math.log(8) - 2.079) < 1e-3 and abs(math.log10(8) - 0.903) < 1e-3


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-logd-family", size=(FULL * 0.85, 2.2), aspect="auto", alt="Four curves for x from near 0 to 8, all through the point (1, 0). Log base 2 of x rises to 3 at x = 8; ln x rises to about 2.08; log x rises to about 0.9; log base one half of x falls to -3 at x = 8 and is the mirror image of log base 2 of x in the x-axis. Near the y-axis the three rising curves go down and the falling one goes up.")
def fig(c):
    halo_axes(c, 0, 8.4, -3.6, 3.6, xticks=[2, 4, 6, 8], yticks=[-3, -2, -1, 1, 2, 3])
    for f, name, col in FUNCS:
        c.function(f, 0.09, 8.2, n=400, color=col)
        c.label((8.2, f(8.2)), name, pos="right", color=col, size="footnotesize")
    c.point((1, 0))
    c.segment((1.1, -0.08), (2.4, -0.55), color="muted", width=0.4)
    c.label((2.4, -0.55), r"(1, 0)", pos="right", size="footnotesize")
