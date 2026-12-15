"""S17, Chapter 11, fig:rfn-vertical (02-rfn-vertical.md).

(a) (x + 1)/(x - 1). (b) (x + 1)/(x - 1)^2. (c) -(x + 1)/(x - 1)^2. Asymptote x = 1.
"""
from mhb.figlib import FULL, figure

fs = [lambda x: (x + 1) / (x - 1), lambda x: (x + 1) / (x - 1) ** 2, lambda x: -(x + 1) / (x - 1) ** 2]
assert fs[0](1.01) > 0 > fs[0](0.99)
assert fs[1](1.01) > 0 and fs[1](0.99) > 0
assert fs[2](1.01) < 0 and fs[2](0.99) < 0


@figure("s17-rfn-vertical", size=(FULL, 2.3), panels=3, share=False, aspect="auto", alt="Three graphs, each with the dotted vertical asymptote x = 1. Left: the graph goes down on the left of the line and up on the right. Middle: it goes up on both sides. Right: it goes down on both sides.")
def vertical(a, b, c):
    caps = ["simple root", "double root", "double root, minus"]
    for pan, f, cap in zip((a, b, c), fs, caps):
        pan.axes(-3, 4, -8, 8, xticks=[1, 3], yticks=[-5, 5])
        pan.segment((1, -8), (1, 8), dash="dotted")
        pan.function(f, -3, 0.97, n=400, ymax=8, color="accent")
        pan.function(f, 1.03, 4, n=400, ymax=8, color="accent")
        pan.caption = cap
