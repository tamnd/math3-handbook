"""S17, Chapter 2, fig:tr-root (05-tr-combine.md).

From y = sqrt x to y = sqrt(4 - 2x): (a) sqrt(2x), (b) sqrt(-2x), (c) sqrt(-2(x - 2)) = sqrt(4 - 2x).
"""
import math

from mhb.figlib import FULL, figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

r0 = lambda x: math.sqrt(x)
r1 = lambda x: math.sqrt(2 * x)
r2 = lambda x: math.sqrt(-2 * x)
r3 = lambda x: math.sqrt(4 - 2 * x)
assert r3(2) == 0 and r3(0) == 2 and r2(-2) == 2
STEPS = [(r0, (0, 4.5), r1, (0, 4.5), (0, 0), "squeeze to half"),
         (r1, (0, 4.5), r2, (-4.5, 0), (0, 0), "mirror in the $y$-axis"),
         (r2, (-4.5, 0), r3, (-2.5, 2), (2, 0), "2 to the right")]


@figure("s17-tr-root", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt="Three panels. The square root curve becomes steeper, is reflected to the left of the y-axis, and moves two units right, ending at the point (2, 0).")
def root(*ps):
    for p, (old, od, new, nd, end, cap) in zip(ps, STEPS):
        if p is ps[2]:
            # in (c) the labels 1 and 3 of y go right of the axis, away from the solid graph; 2 stays on the left,
            # since the dashed graph meets the axis at (0, 2)
            p.axes(-4.5, 4.5, -0.4, 3.4, xticks=[-4, -2, 2], yticks=[1, 2, 3], yticklabels=["", "2", ""])
            for t in (1, 3):
                p.label((0, t), f"{t}", pos="right", size="footnotesize", gap=2.6)
        else:
            # in (a) and (b) a graph meets the labels of y on both sides of the axis: they get a halo
            _n = len(p.items)
            p.axes(-4.5, 4.5, -0.4, 3.4, xticks=[-4, -2, 2], yticks=[1, 2, 3])
            halo_ticks(p, _n)
        p.function(old, od[0], od[1], n=400, color="ink")
        p.function(new, nd[0], nd[1], n=400, color="accent", dash="dashed")
        p.point(end, color="accent")
        p.caption = cap
