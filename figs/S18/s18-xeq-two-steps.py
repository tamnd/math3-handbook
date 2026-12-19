"""S18, Chapter 9, fig:xeq-two-steps (03-xeq-quadratic.md).

(a) u^2 - 6u + 8 = 0 at u = 2 and u = 4. (b) u = 2^x meets u = 2 at x = 1 and u = 4 at x = 2.
"""
import math

from mhb.figlib import FULL, figure


def q(u):
    return u * u - 6 * u + 8


assert q(2) == q(4) == 0 and q(3) == -1 and 4 ** 1 - 6 * 2 ** 1 + 8 == 0 and 4 ** 2 - 6 * 2 ** 2 + 8 == 0


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-xeq-two-steps", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt="Two graphs. Left: a parabola in u that opens upward, with lowest point (3, -1), crossing the u-axis at 2 and 4. Right: the rising curve u = 2 to the x and two dashed horizontal lines at u = 2 and u = 4; the curve meets them at x = 1 and x = 2.")
def two_steps(a, b):
    halo_axes(a, -0.5, 6.2, -1.6, 5, xlabel="u", xticks=[2, 4], yticks=[-1, 2, 4])
    a.function(q, 0.6, 5.4, n=201, color="accent")
    a.points([(2, 0), (4, 0)], color="ink")
    a.label((5.4, q(5.4)), "u^2 - 6u + 8", pos="left", color="accent")
    a.caption = "step 1: solve for $u$"
    halo_axes(b, -1.5, 3.2, 0, 6, ylabel="u", xticks=[1, 2], yticks=[2, 4])
    b.function(lambda x: 2 ** x, -1.5, math.log2(5.6), n=201, color="accent")
    for u in (2, 4):
        b.segment((-1.5, u), (3.2, u), color="muted", dash="dashed")
        b.segment((math.log2(u), 0), (math.log2(u), u), color="light", dash="dotted")
        b.point((math.log2(u), u), color="ink")
    b.label((math.log2(5.6), 5.6), "u = 2^x", pos="right", color="accent")
    b.caption = "step 2: solve $2^x = u$"
