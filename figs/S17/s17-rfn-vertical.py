"""S17, Chapter 11, fig:rfn-vertical (02-rfn-vertical.md).

(a) (x + 1)/(x - 1). (b) (x + 1)/(x - 1)^2. (c) -(x + 1)/(x - 1)^2. Asymptote x = 1.
"""
from mhb.figlib import FULL, figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

fs = [lambda x: (x + 1) / (x - 1), lambda x: (x + 1) / (x - 1) ** 2, lambda x: -(x + 1) / (x - 1) ** 2]
assert fs[0](1.01) > 0 > fs[0](0.99)
assert fs[1](1.01) > 0 and fs[1](0.99) > 0
assert fs[2](1.01) < 0 and fs[2](0.99) < 0


@figure("s17-rfn-vertical", size=(FULL, 2.3), panels=3, share=False, aspect="auto", alt="Three graphs, each with the dotted vertical asymptote x = 1. Left: the graph goes down on the left of the line and up on the right. Middle: it goes up on both sides. Right: it goes down on both sides.")
def vertical(a, b, c):
    caps = ["simple root", "double root", "double root, minus"]
    for pan, f, cap in zip((a, b, c), fs, caps):
        # in (c) the right branch runs just under the x-axis, so its labels 3 and x go above the axis
        low = pan is c
        _n = len(pan.items)
        pan.axes(-3, 4, -8, 8, xticks=[1, 3], yticks=[-5, 5], xticklabels=["1", "" if low else "3"],
                 xlabel="" if low else "x")
        halo_ticks(pan, _n)
        if low:
            pan.label((3, 0), "3", pos="above", size="footnotesize", gap=2.6)
            pan.label((4.35, 0), "x", pos="above left", gap=2)
        pan.segment((1, -8), (1, 8), dash="dotted")
        pan.function(f, -3, 0.97, n=400, ymax=8, color="accent")
        pan.function(f, 1.03, 4, n=400, ymax=8, color="accent")
        pan.caption = cap
