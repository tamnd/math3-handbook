"""S18, Chapter 7, fig:logd-opening (index.md).

y = 2^x meets the line y = 10 at one point, above x = log2 10 ~ 3.32, between 3 and 4.
"""
import math

from mhb.figlib import FULL, figure

X = math.log2(10)
assert 3 < X < 4 and abs(X - 3.3219) < 1e-4
assert 2 ** 3 < 10 < 2 ** 4


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw, halo=True)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-logd-opening", size=(FULL * 0.85, 2.0), aspect="auto", alt="The curve y = 2 to the x for x from -1 to 4, rising from near the x-axis to 16. A horizontal line y = 10 crosses it at one point. A dotted line drops from this point to the x-axis at about 3.32, between the marks 3 and 4, labelled log base 2 of 10. The points (3, 8) and (4, 16) are marked.")
def fig(c):
    halo_axes(c, -1.2, 4.4, 0, 18.5, xticks=[1, 2, 3, 4], yticks=[2, 4, 8, 10, 16])
    c.function(lambda x: 2 ** x, -1.2, 4.05, n=301, color="accent")
    c.segment((-1.2, 10), (4.4, 10), color="muted")
    c.label((-0.7, 10), "y = 10", pos="above", color="muted", size="footnotesize")
    c.label((1.6, 2 ** 1.6), "y = 2^x", pos="above left", color="accent")
    c.segment((X, 0), (X, 10), color="muted", dash="dotted")
    c.point((X, 10), color="ink")
    c.points([(3, 8), (4, 16)], labels=["(3, 8)", "(4, 16)"], pos=["above left", "right"], size="footnotesize", halo=True)
    c.label((X, 4.5), r"\log_2 10 \approx 3.32", pos="left", size="footnotesize")
