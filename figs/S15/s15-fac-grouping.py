"""S15, Chapter 5, fig:fac-grouping.

x = 2.2, y = 1.3, a = 1.2, b = 0.8. (a) Two rectangles a by (x + y) and b by (x + y), apart; each split into the
parts ax, ay and bx, by. (b) Stacked on their common side x + y: one rectangle (a + b) by (x + y).
"""
from mhb.figlib import WIDE, figure, style

XX, YY, A, B = 2.2, 1.3, 1.2, 0.8
assert abs(A * (XX + YY) + B * (XX + YY) - (A + B) * (XX + YY)) < 1e-12


def two(c, y0, h, name, k):
    c.region([(0, y0), (XX, y0), (XX, y0 + h), (0, y0 + h)], color="accent", k=k, edge="ink")
    c.region([(XX, y0), (XX + YY, y0), (XX + YY, y0 + h), (XX, y0 + h)], color="accent", k=k + 0.05, edge="ink")
    c.label((XX / 2, y0 + h / 2), name + "x", pos="center", size="footnotesize")
    c.label((XX + YY / 2, y0 + h / 2), name + "y", pos="center", size="footnotesize")


@figure("s15-fac-grouping", size=(WIDE, 1.6), panels=2, share=True, alt="Left: two separate rectangles of the same width x plus y; the upper one of height a has the parts ax and ay, the lower one of height b has the parts bx and by. Right: the two rectangles stacked into one rectangle of width x plus y and height a plus b.")
def grouping(p, q):
    two(p, B + 0.35, A, "a", 0.8)
    two(p, 0, B, "b", 0.88)
    p.brace((-0.08, B + 0.35), (-0.08, B + 0.35 + A), "a", size="footnotesize")
    p.brace((-0.08, 0), (-0.08, B), "b", size="footnotesize")
    p.brace((XX, -0.08), (0, -0.08), "x", size="footnotesize")
    p.brace((XX + YY, -0.08), (XX, -0.08), "y", size="footnotesize")
    p.caption = r"$a(x + y) + b(x + y)$"
    two(q, B, A, "a", 0.8)
    two(q, 0, B, "b", 0.88)
    q.brace((-0.08, 0), (-0.08, A + B), "a + b", size="footnotesize")
    q.brace((XX + YY, -0.08), (0, -0.08), "x + y", size="footnotesize")
    q.caption = r"$(a + b)(x + y)$"
