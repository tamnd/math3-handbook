"""S24, Chapter 3, fig:ieq-opening (index.md).

Rectangles of perimeter 20. Left: three of them drawn from one corner, with sides 2 x 8, 5 x 5 and 8 x 2; their far
corners lie on the line x + y = 10. Right: the area A = x(10 - x) against the side x, with the nine rectangles of whole
sides as dots and the top at (5, 25).
"""
from mhb.figlib import WIDE, figure

A = lambda x: x * (10 - x)
assert [A(x) for x in range(1, 10)] == [9, 16, 21, 24, 25, 24, 21, 16, 9]
assert all(A(x / 10) <= 25 for x in range(0, 101))

ALT = ("Two panels. Left: axes from 0 to 10. Three rectangles share the corner at the origin: a tall one 2 wide and 8 "
       "high, a square 5 by 5 (shaded), and a flat one 8 wide and 2 high. Their far corners lie on the dashed line "
       "x + y = 10. Right: the graph of the area x(10 - x) against x from 0 to 10, an upside-down parabola with dots "
       "at x = 1 to 9 and its top at (5, 25).")


@figure("s24-ieq-opening", size=(WIDE, 2.7), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 10.8, 0, 10.8, xticks=[2, 5, 8, 10], yticks=[2, 5, 8, 10])
    a.segment((0, 10), (10, 0), color="ink", dash="dashed")
    a.region([(0, 0), (5, 0), (5, 5), (0, 5)], color="accent", k=0.75)
    for w in (2, 5, 8):
        a.polygon([(0, 0), (w, 0), (w, 10 - w), (0, 10 - w)], color="accent")
        a.point((w, 10 - w), color="accent")
    a.label((3.5, 3.5), r"25", pos="center", size="footnotesize")
    a.label((1.0, 6.5), r"16", pos="center", size="footnotesize")
    a.label((6.5, 1.0), r"16", pos="center", size="footnotesize")
    a.label((7.4, 3.6), r"x + y = 10", pos="right", size="footnotesize")
    a.caption = "Three rectangles"
    b.axes(0, 10.8, 0, 29, xticks=[1, 3, 5, 7, 9], yticks=[9, 16, 21, 25], ylabel="A")
    b.function(A, 0, 10, n=200)
    for x in range(1, 10):
        b.point((x, A(x)), color="accent")
    b.helper((5, 0), (5, 25))
    b.label((5, 25), r"(5, 25)", pos="above", size="footnotesize")
    b.label((8.2, 23), r"A = x(10 - x)", pos="right", size="footnotesize")
    b.caption = "The area against the side"
