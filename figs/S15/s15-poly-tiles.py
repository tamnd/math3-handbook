"""S15, Chapter 3, fig:poly-tiles.

Tiles for 2x^2 + 3x + 1: two squares x by x, three strips x by 1, one unit square. Drawn with x = 2 and 1 = 0.5.
"""
from mhb.figlib import WIDE, figure, style

X, U = 2.0, 0.5
COUNTS = {"x^2": 2, "x": 3, "1": 1}
assert COUNTS == {"x^2": 2, "x": 3, "1": 1}


def tile(c, x0, y0, w, h, lab, k):
    c.region([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="accent", k=k, edge="ink")
    c.label((x0 + w / 2, y0 + h / 2), lab, pos="center", size="footnotesize")


@figure("s15-poly-tiles", size=(WIDE, 1.5), alt="Two large squares labelled x squared, three long thin tiles labelled x and one small square labelled 1, in a row. Plus signs stand between the groups.")
def tiles(c):
    x = 0.0
    for _ in range(2):
        tile(c, x, 0, X, X, "x^2", 0.75)
        x += X + 0.25
    c.label((x + 0.2, X / 2), "+", pos="center")
    x += 0.65
    for _ in range(3):
        tile(c, x, 0, U, X, "x", 0.88)
        x += U + 0.2
    c.label((x + 0.2, X / 2), "+", pos="center")
    x += 0.65
    tile(c, x, 0, U, U, "1", 0.95)
    c.brace((X, -0.1), (0, -0.1), "x", size="scriptsize")
    c.brace((x + U, -0.1), (x, -0.1), "1", size="scriptsize")
