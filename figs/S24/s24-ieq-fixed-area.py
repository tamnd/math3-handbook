"""S24, Chapter 3, fig:ieq-fixed-area (05-ieq-optimize.md).

Rectangles of area 36. Left: three of them from one corner, 4 x 9, 6 x 6 and 9 x 4, with their far corners on the
curve xy = 36. Right: the perimeter P = 2(x + 36/x) against the side x; it is least, 24, at the square x = 6.
"""
from mhb.figlib import WIDE, figure

P = lambda x: 2 * (x + 36 / x)
assert P(6) == 24 and P(4) == 26 and P(9) == 26
assert all(P(x / 10) >= 24 for x in range(20, 200))

ALT = ("Two panels. Left: axes from 0 to 13; the curve xy = 36 from (3, 12) to (12, 3); three rectangles from the "
       "origin with far corners (4, 9), (6, 6) and (9, 4) on the curve, the square shaded. Right: the graph of the "
       "perimeter 2(x + 36/x) for x from 2.5 to 16, a valley with its lowest point (6, 24) and the values 26 at x = 4 "
       "and x = 9 marked.")


@figure("s24-ieq-fixed-area", size=(WIDE, 2.7), panels=2, share=False, aspect="auto", alt=ALT)
def fixed_area(a, b):
    a.axes(0, 13.2, 0, 13.2, xticks=[4, 6, 9, 12], yticks=[4, 6, 9, 12])
    a.function(lambda x: 36 / x, 2.9, 12.5, n=200, color="ink", dash="dashed")
    a.region([(0, 0), (6, 0), (6, 6), (0, 6)], color="accent", k=0.75)
    for w in (4, 6, 9):
        a.polygon([(0, 0), (w, 0), (w, 36 / w), (0, 36 / w)], color="accent")
        a.point((w, 36 / w), color="accent")
    a.label((12.3, 3.0), r"xy = 36", pos="above", size="footnotesize")
    a.caption = "Three rectangles"
    b.axes(0, 16.6, 0, 42, xticks=[4, 6, 9, 12, 15], yticks=[12, 24, 36], ylabel="P")
    b.function(P, 2.6, 16, n=200)
    b.helper((6, 0), (6, 24))
    b.helper((0, 24), (6, 24))
    for x in (4, 6, 9):
        b.point((x, P(x)), color="accent")
    b.label((6, 24), r"(6, 24)", pos="below right", size="footnotesize")
    b.label((11.5, 17), r"P = 2\left(x + \tfrac{36}{x}\right)", pos="center", size="footnotesize")
    b.caption = "The perimeter against the side"
