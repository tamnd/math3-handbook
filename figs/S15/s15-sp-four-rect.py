"""S15, Chapter 4, fig:sp-four-rect.

Four rectangles a by b (a = 3, b = 1.3) placed in a pinwheel inside a square of side a + b; the hole in the middle
is a square of side a - b. So (a + b)^2 = 4ab + (a - b)^2.
"""
from mhb.figlib import HALF, figure, style

A, B = 3.0, 1.3
S = A + B
RECTS = [(0, 0, A, B), (A, 0, S, A), (B, A, S, S), (0, B, B, S)]
assert all(abs((x1 - x0) * (y1 - y0) - A * B) < 1e-12 for x0, y0, x1, y1 in RECTS)
assert abs(S * S - (4 * A * B + (A - B) ** 2)) < 1e-12


@figure("s15-sp-four-rect", size=(HALF, 2.0), alt="A square of side a plus b filled by four shaded rectangles a by b, placed around the centre like the blades of a windmill. In the middle is a white square hole of side a minus b.")
def four_rect(c):
    for x0, y0, x1, y1 in RECTS:
        c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=0.78, edge="ink")
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), "ab", pos="center", size="footnotesize")
    c.region([(B, B), (A, B), (A, A), (B, A)], color="accent", k=0.99, edge="ink")
    c.label(((A + B) / 2, (A + B) / 2), "(a-b)^2", pos="center", size="footnotesize")
    c.brace((A, -0.1), (0, -0.1), "a", size="footnotesize")
    c.brace((S, -0.1), (A, -0.1), "b", size="footnotesize")
    c.brace((-0.1, B), (-0.1, S), "a", size="footnotesize")
    c.brace((-0.1, 0), (-0.1, B), "b", size="footnotesize")
