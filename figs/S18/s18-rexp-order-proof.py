"""S18, Chapter 3, fig:rexp-order-proof (01-rexp-order.md).

The proof of prop:rexp-order for b = 2, r = 1/2, s = 3/2: the points (r, 2^r) and (s, 2^s) on y = 2^x, and the
heights 2^(1/2) and 2^(3/2) = 2 * 2^(1/2).
"""
import math

from mhb.figlib import FULL, figure

r, s = 0.5, 1.5
yr, ys = 2 ** r, 2 ** s
assert abs(yr - math.sqrt(2)) < 1e-12 and abs(ys / yr - 2) < 1e-12 and abs(2 ** (s - r) - 2) < 1e-12


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-rexp-order-proof", size=(FULL, 2.4), aspect="auto", alt="The curve y = 2 to the x, faint, with two marked points: at x = 1/2 the height is 2 to the 1/2, about 1.41, and at x = 3/2 the height is 2 to the 3/2, about 2.83, twice as high. Vertical segments from the x-axis show the two heights.")
def order_proof(c):
    halo_axes(c, -0.6, 2.1, -0.1, 3.6, xticks=[0.5, 1, 1.5, 2], yticks=[1, 2, 3],
                 xticklabels=[r"\tfrac{1}{2}", "1", r"\tfrac{3}{2}", "2"])
    c.function(lambda x: 2 ** x, -0.6, 1.8, n=201, color="muted")
    c.segment((r, 0), (r, yr), color="accent")
    c.segment((s, 0), (s, ys), color="accent")
    c.point((r, yr), color="accent", label=r"2^{1/2}", pos="above left")
    c.point((s, ys), color="accent", label=r"2^{3/2} = 2^{1} \cdot 2^{1/2}", pos="above left")
    c.segment((r, yr), (s, yr), color="muted", dash="dotted")
    c.brace((s + 0.04, ys), (s + 0.04, yr), r"\times 2^{s - r} = \times 2", color="ink")
