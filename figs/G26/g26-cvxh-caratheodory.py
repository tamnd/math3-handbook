"""G26, Chapter 1, fig:cvxh-caratheodory. The centre of a hexagon as a combination of six, three and two corners.

The hexagon has the corners x_1 = (2, 0), x_2 = (1, 2), x_3 = (-1, 2), x_4 = (-2, 0), x_5 = (-1, -2), x_6 = (1, -2).
The origin is the mean of the six corners. The affine relation x_1 - x_2 + x_3 - x_4 + x_5 - x_6 = 0 removes x_1, x_3
and x_5 in one step and leaves the weights 1/3 on x_2, x_4, x_6. The program of the chapter uses another relation
and reaches the weights 1/2 on x_1 and x_4. The program checks the three combinations.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

X = [(2, 0), (1, 2), (-1, 2), (-2, 0), (-1, -2), (1, -2)]


def comb(w):
    return (sum(F(c) * p[0] for c, p in zip(w, X)), sum(F(c) * p[1] for c, p in zip(w, X)))


W6 = [F(1, 6)] * 6
W3 = [0, F(1, 3), 0, F(1, 3), 0, F(1, 3)]
W2 = [F(1, 2), 0, 0, F(1, 2), 0, 0]
for w in (W6, W3, W2):
    assert sum(w) == 1 and comb(w) == (0, 0)
assert [a - b for a, b in zip(W6, W3)] == [F(1, 6) * c for c in (1, -1, 1, -1, 1, -1)]
POS = ("right", "above right", "above left", "left", "below left", "below right")

ALT = ("Three copies of a hexagon with its centre marked. Left: all six corners are marked. Middle: the triangle on "
       "the second, fourth and sixth corner is shaded, and the centre lies inside it. Right: the segment from the first "
       "to the fourth corner is drawn thick and passes through the centre.")


@figure("g26-cvxh-caratheodory", size=(FULL, 1.75), panels=3, alt=ALT)
def caratheodory(a, b, c):
    for p in (a, b, c):
        p.view(-3.0, 3.0, -2.7, 2.7)
        p.polygon(X, color="muted", width=0.6)
        p.point((0, 0), color="accent")
    for i, x in enumerate(X):
        a.point(x, rf"x_{i + 1}", pos=POS[i])
    b.region([X[1], X[3], X[5]], color="accent", edge="accent")
    for i in (1, 3, 5):
        b.point(X[i], rf"x_{i + 1}", pos=POS[i])
    c.segment(X[0], X[3], color="accent", width=1.4)
    for i in (0, 3):
        c.point(X[i], rf"x_{i + 1}", pos=POS[i])
    a.caption = r"six corners"
    b.caption = r"three corners"
    c.caption = r"two corners"
