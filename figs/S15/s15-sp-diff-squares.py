"""S15, Chapter 4, fig:sp-diff-squares.

a = 3, b = 1.2. (a) A square of side a; the square of side b in its upper right corner is cut away (dashed). The
rest is a lower rectangle a by (a - b) and an upper rectangle (a - b) by b (darker). (b) The upper rectangle turns
and stands at the right end of the lower one: a rectangle (a + b) by (a - b).
"""
from mhb.figlib import WIDE, figure, style

A, B = 3.0, 1.2
D = A - B
assert abs(A * D + D * B - (A * A - B * B)) < 1e-12 and abs((A + B) * D - (A * A - B * B)) < 1e-12


def rect(c, x0, y0, x1, y1, k):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=k, edge="ink")


@figure("s15-sp-diff-squares", size=(WIDE, 1.8), panels=2, ratios=(1, 1.35), share=True, alt="Left: a square of side a with a small square of side b cut away at its upper right corner, drawn dashed. The rest is a wide lower rectangle and a darker upper rectangle. Right: the darker rectangle is turned and placed at the right end of the lower one; together they form a long rectangle of length a plus b and height a minus b.")
def diff_squares(p, q):
    rect(p, 0, 0, A, D, 0.9)
    rect(p, 0, D, D, A, 0.7)
    p.path([(D, D), (A, D), (A, A), (D, A)], closed=True, color="muted", dash="dashed")
    p.label((D + B / 2, D + B / 2), "b^2", pos="center", size="footnotesize", color="muted")
    p.brace((A, -0.1), (0, -0.1), "a", size="footnotesize")
    p.brace((-0.1, 0), (-0.1, D), "a - b", size="footnotesize")
    p.brace((-0.1, D), (-0.1, A), "b", size="footnotesize")
    p.brace((0, A + 0.1), (D, A + 0.1), "a - b", size="footnotesize")
    p.caption = r"$a^2 - b^2$"
    rect(q, 0, 0, A, D, 0.9)
    rect(q, A, 0, A + B, D, 0.7)
    q.brace((A, -0.1), (0, -0.1), "a", size="footnotesize")
    q.brace((A + B, -0.1), (A, -0.1), "b", size="footnotesize")
    q.brace((-0.1, 0), (-0.1, D), "a - b", size="footnotesize")
    q.caption = r"$(a + b)(a - b)$"
