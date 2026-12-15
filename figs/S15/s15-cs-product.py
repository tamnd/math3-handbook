"""S15, Chapter 7, fig:cs-product (05-cs-least-value.md).

Three rectangles with the perimeter 20 (sides x and 10 - x), at the scale S = 0.3: 2 by 8 (area 16), 4 by 6 (area
24), and the square 5 by 5 (area 25, accent).
"""
from mhb.figlib import FULL, figure

S = 0.3
CASES = [(2, 8), (4, 6), (5, 5)]
assert all(u + v == 10 and u * v == 25 - (u - 5) ** 2 for u, v in CASES)


def rect(c, u, v, k):
    c.region([(0, 0), (u * S, 0), (u * S, v * S), (0, v * S)], color="accent", k=k, edge="ink")
    c.label((u * S / 2, v * S / 2), str(u * v), pos="center", size="footnotesize")
    c.brace((u * S, -0.06), (0, -0.06), str(u), size="footnotesize")
    c.brace((-0.06, 0), (-0.06, v * S), str(v), size="footnotesize")


@figure("s15-cs-product", size=(FULL, 1.6), panels=3, share=True, alt="Three rectangles drawn to the same scale. A tall rectangle 2 by 8 with area 16, a rectangle 4 by 6 with area 24, and a square 5 by 5 with area 25, shaded darker.")
def product(a, b, c):
    for panel, (u, v), k in zip((a, b, c), CASES, (0.92, 0.88, 0.75)):
        rect(panel, u, v, k)
        panel.caption = rf"${u} \times {v}$, area {u * v}"
