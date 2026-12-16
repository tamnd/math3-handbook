"""S24, Chapter 3, fig:ieq-four-rectangles (04-ieq-am-gm.md).

Four rectangles a by b (a = 3, b = 1) laid around a square hole inside a square of side a + b. The big square has the
area (a + b)^2, the four rectangles 4ab, and the hole (a - b)^2. So (a + b)^2 = 4ab + (a - b)^2 >= 4ab.
"""
from mhb.figlib import HALF, figure

a, b = 3, 1
rects = [[(0, 0), (a, 0), (a, b), (0, b)], [(a, 0), (a + b, 0), (a + b, a), (a, a)],
         [(b, a), (a + b, a), (a + b, a + b), (b, a + b)], [(0, b), (b, b), (b, a + b), (0, a + b)]]
assert (a + b) ** 2 == 4 * a * b + (a - b) ** 2

ALT = ("A square of side a + b made of four shaded rectangles, each a long and b wide, laid around the sides like a "
       "pinwheel. In the middle is an unshaded square hole of side a - b. Braces mark a and b along the bottom side.")


@figure("s24-ieq-four-rectangles", size=(HALF, 2.4), aspect="equal", alt=ALT)
def four(c):
    for pts in rects:
        c.region(pts, color="accent", k=0.75, edge="accent")
    c.polygon([(0, 0), (a + b, 0), (a + b, a + b), (0, a + b)], color="ink")
    for x, y in ((1.5, 0.5), (3.5, 1.5), (2.5, 3.5), (0.5, 2.5)):
        c.label((x, y), r"ab", pos="center", size="footnotesize")
    c.label((2, 2), r"(a - b)^2", pos="center", size="footnotesize")
    c.brace((a, -0.12), (0, -0.12), r"a", size="footnotesize")
    c.brace((a + b, -0.12), (a, -0.12), r"b", size="footnotesize")
