"""S17, Chapter 2, fig:tr-steps (05-tr-combine.md).

From y = x^2 to y = -2(x + 1)^2 + 3: (a) (x + 1)^2, (b) 2(x + 1)^2, (c) -2(x + 1)^2, (d) -2(x + 1)^2 + 3.
In each panel the previous curve is solid ink and the new one is dashed accent.
"""
from mhb.figlib import FULL, figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

s0 = lambda x: x * x
s1 = lambda x: (x + 1) ** 2
s2 = lambda x: 2 * (x + 1) ** 2
s3 = lambda x: -2 * (x + 1) ** 2
s4 = lambda x: -2 * (x + 1) ** 2 + 3
assert s4(-1) == 3 and s4(0) == 1 and s4(-2) == 1
STEPS = [(s0, s1, (-1, 0), "1 to the left"), (s1, s2, (-1, 0), "stretch by 2"),
         (s2, s3, (-1, 0), "mirror"), (s3, s4, (-1, 3), "3 up")]


@figure("s17-tr-steps", size=(FULL, 1.9), panels=4, share=False, aspect="auto", alt="Four small panels. A parabola moves one unit left, becomes narrower, is turned upside down, and moves three units up, ending with its vertex at (-1, 3).")
def steps(*ps):
    for p, (old, new, v, cap) in zip(ps, STEPS):
        _n = len(p.items)
        p.axes(-3.5, 2, -4.5, 4.5, xticks=[-2, -1, 1], yticks=[-3, 3])
        halo_ticks(p, _n)
        p.function(old, -3.5, 2, color="ink", ymax=4.5)
        p.function(new, -3.5, 2, color="accent", dash="dashed", ymax=4.5)
        p.point(v, color="accent")
        p.caption = cap
