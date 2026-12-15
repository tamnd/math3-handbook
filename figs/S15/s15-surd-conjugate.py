"""S15, Chapter 2, fig:surd-conjugate.

(a) A square of side x minus a square of side y in its corner: the area x^2 - y^2, cut into a rectangle x by (x - y)
and a strip (x - y) by y. (b) The strip turned and put beside the rectangle: a rectangle (x + y) by (x - y).
"""
from mhb.figlib import WIDE, figure, style

X, Y = 3.0, 1.2
assert abs((X + Y) * (X - Y) - (X * X - Y * Y)) < 1e-12
assert abs(X * (X - Y) + (X - Y) * Y - (X * X - Y * Y)) < 1e-12
H = X - Y


@figure("s15-surd-conjugate", size=(WIDE, 1.8), panels=2, ratios=(1, 1.35), alt="Left: a large square of side x with a small square of side y missing from its top right corner; the top left strip of the remaining L shape is shaded. Right: the L shape rearranged into a long rectangle with sides x plus y and x minus y, the shaded strip now at its right end.")
def conjugate(a, b):
    a.polygon([(X - Y, X - Y), (X, X - Y), (X, X), (X - Y, X)], color="muted", width=style.CONSTR, dash="dashed")
    a.region([(0, 0), (X, 0), (X, H), (0, H)], color="accent", k=0.88, edge="ink")
    a.region([(0, H), (H, H), (H, X), (0, X)], color="accent", k=0.6, edge="ink")
    a.label((X / 2, 0), "x", pos="below", size="footnotesize")
    a.label((0, X / 2), "x", pos="left", size="footnotesize")
    a.label((X - Y / 2, X), "y", pos="above", size="footnotesize", color="muted")
    a.label((X, X - Y / 2), "y", pos="right", size="footnotesize", color="muted")
    a.label((X / 2, H / 2), "x^2 - y^2", pos="center", size="footnotesize")
    a.caption = "$x^2 - y^2$"
    b.region([(0, 0), (X, 0), (X, H), (0, H)], color="accent", k=0.88, edge="ink")
    b.region([(X, 0), (X + Y, 0), (X + Y, H), (X, H)], color="accent", k=0.6, edge="ink")
    b.brace((X + Y, -0.15), (0, -0.15), "x + y", size="footnotesize")
    b.label((0, H / 2), "x - y", pos="left", size="footnotesize")
    b.caption = "$(x + y)(x - y)$"
