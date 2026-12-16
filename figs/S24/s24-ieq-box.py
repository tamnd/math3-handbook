"""S24, Chapter 3, fig:ieq-box (05-ieq-optimize.md).

An open box from a square sheet of side 12. Left: the sheet with a square of side x cut from each corner (here
x = 2) and the fold lines dashed. Right: the volume V = x(12 - 2x)^2 for 0 <= x <= 6, largest, 128, at x = 2.
"""
from mhb.figlib import WIDE, figure

V = lambda x: x * (12 - 2 * x) ** 2
assert V(2) == 128 and V(1) == 100 and V(3) == 108
assert all(V(x / 100) <= 128 for x in range(0, 601))

ALT = ("Two panels. Left: a square sheet of side 12 with a small shaded square of side x = 2 at each corner, cut out, "
       "and dashed fold lines around the middle square of side 12 - 2x. Right: the graph of V = x(12 - 2x) squared "
       "for x from 0 to 6, a hump with its top at (2, 128), falling to 0 at x = 6.")


@figure("s24-ieq-box", size=(WIDE, 2.6), panels=2, share=False, aspect="auto", ratios=(1.15, 1), alt=ALT)
def box(a, b):
    s, x = 12, 2
    for cx, cy in ((0, 0), (s - x, 0), (s - x, s - x), (0, s - x)):
        a.region([(cx, cy), (cx + x, cy), (cx + x, cy + x), (cx, cy + x)], color="muted", k=0.6, edge="muted")
    a.path([(x, 0), (s - x, 0), (s - x, x), (s, x), (s, s - x), (s - x, s - x), (s - x, s), (x, s), (x, s - x),
            (0, s - x), (0, x), (x, x)], color="ink", closed=True)
    a.polygon([(x, x), (s - x, x), (s - x, s - x), (x, s - x)], color="accent", dash="dashed")
    a.label((s / 2, s / 2), r"12 - 2x", pos="center", size="footnotesize")
    a.label((x / 2, s - x / 2), r"x", pos="center", size="footnotesize")
    a.label((s - x / 2, x / 2), r"x", pos="center", size="footnotesize")
    a.brace((s, -0.4), (0, -0.4), r"12", size="footnotesize")
    a.caption = "The sheet"
    b.axes(0, 6.6, 0, 150, xticks=[1, 2, 3, 4, 5, 6], yticks=[50, 100, 128], ylabel="V")
    b.function(V, 0, 6, n=200)
    b.helper((2, 0), (2, 128))
    b.point((2, 128), color="accent")
    b.label((2, 128), r"(2, 128)", pos="above right", size="footnotesize")
    b.label((5.0, 122), r"V = x(12 - 2x)^2", pos="center", size="footnotesize")
    b.caption = "The volume against the cut"
