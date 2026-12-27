"""S24, Chapter 2, fig:nfo-add-heights (01-nfo-sums-products.md).

y = x + 1/x for x > 0 (solid) and its parts y = x and y = 1/x (dashed). At x = 1/2, 1 and 3 the bar of x (dark)
carries the bar of 1/x (light) on top, and the two bars end on the graph of the sum. The lowest point is (1, 2).
"""
from mhb.figlib import WIDE, figure, tint

s = lambda x: x + 1 / x
assert s(1) == 2 and all(s(x) >= 2 for x in [0.2, 0.5, 0.9, 1.1, 2, 4])
assert s(0.5) == 2.5 and abs(s(3) - 10 / 3) < 1e-12

ALT = ("Axes with x from 0 to 4.5 and y from 0 to 5. The dashed line y = x and the dashed curve y = 1/x cross at "
       "(1, 1). The solid curve y = x + 1/x comes down from high up near the y-axis, reaches its lowest point (1, 2), "
       "and then rises close above the line y = x. At x = 1/2, 1 and 3, a dark bar from the axis up to the line "
       "y = x carries a light bar of height 1/x, and the top of the light bar touches the solid curve.")


@figure("s24-nfo-add-heights", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def add_heights(c):
    c.axes(0, 4.6, 0, 5.2, xticks=[0.5, 1, 2, 3, 4], xticklabels=[r"\tfrac12", "1", "2", "3", "4"],
           yticks=[1, 2, 3, 4, 5])
    c.function(lambda x: x, 0, 4.6, color="ink", dash="dashed")
    c.function(lambda x: 1 / x, 0.2, 4.6, color="ink", dash="dashed")
    c.function(s, 0.21, 4.6, n=300)
    w = 0.09
    for x in (0.5, 1, 3):
        c.region([(x - w, 0), (x + w, 0), (x + w, x), (x - w, x)], color="muted", k=0.15)
        c.region([(x - w, x), (x + w, x), (x + w, s(x)), (x - w, s(x))], color="accent", k=0.78)
    c.point((1, 2), color="accent")
    c.label((1, 2), "(1, 2)", pos="below right", gap=8, color="accent", size="footnotesize")   # clear of the bar
    c.label((4.4, 4.4 + 1 / 4.4), r"y = x + \tfrac{1}{x}", pos="above left", size="footnotesize")
    c.label((4.5, 4.5), "y = x", pos="below right", size="footnotesize")
    c.label((4.0, 0.25), r"y = \tfrac{1}{x}", pos="above", size="footnotesize")
