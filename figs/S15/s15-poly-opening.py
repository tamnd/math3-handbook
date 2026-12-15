"""S15, Chapter 3, fig:poly-opening.

(a) A sheet of 30 by 20 with a square of side x = 5 cut from each corner; dashed fold lines. (b) The open box in an
oblique view: base (30 - 2x) by (20 - 2x), height x.
"""
import math

from mhb.figlib import WIDE, figure, style

L, W, X = 30, 20, 5
assert X * (L - 2 * X) * (W - 2 * X) == 4 * X ** 3 - 100 * X ** 2 + 600 * X == 1000
A, B, H = L - 2 * X, W - 2 * X, X
K, T = 0.5, math.radians(30)


def P(x, y, z):
    """Oblique view: the depth y goes up and to the right at half length."""
    return (x + K * y * math.cos(T), z + K * y * math.sin(T))


@figure("s15-poly-opening", size=(WIDE, 1.9), panels=2, ratios=(1.0, 1.0), share=False, alt="Left: a rectangle 30 by 20 with a small square of side x shaded in each corner and dashed lines where the flaps fold. Right: the open box made from it, with base 30 minus 2x by 20 minus 2x and height x.")
def opening(a, b):
    a.polygon([(X, 0), (L - X, 0), (L - X, X), (L, X), (L, W - X), (L - X, W - X), (L - X, W), (X, W), (X, W - X),
               (0, W - X), (0, X), (X, X)], color="ink", width=style.VECTOR)
    for (x0, y0) in [(0, 0), (L - X, 0), (0, W - X), (L - X, W - X)]:
        a.polygon([(x0, y0), (x0 + X, y0), (x0 + X, y0 + X), (x0, y0 + X)], color="muted", dash="dashed",
                  width=style.CONSTR)
        a.region([(x0, y0), (x0 + X, y0), (x0 + X, y0 + X), (x0, y0 + X)], color="muted", k=0.85)
    a.polygon([(X, X), (L - X, X), (L - X, W - X), (X, W - X)], color="accent", dash="dashed", width=style.CONSTR)
    a.region([(X, X), (L - X, X), (L - X, W - X), (X, W - X)], color="accent", k=0.88)
    a.brace((L, -1), (0, -1), "30", size="footnotesize")
    a.brace((-1, 0), (-1, W), "20", size="footnotesize")
    a.label((X / 2, W - X / 2), "x", pos="center", size="footnotesize")
    a.label((L - X / 2, X / 2), "x", pos="center", size="footnotesize")
    a.label((L / 2, W / 2), r"\text{base}", pos="center", size="footnotesize", color="accent")
    a.caption = "the sheet"
    bottom = [P(0, 0, 0), P(A, 0, 0), P(A, B, 0), P(0, B, 0)]
    top = [P(0, 0, H), P(A, 0, H), P(A, B, H), P(0, B, H)]
    b.region([P(0, B, 0), P(A, B, 0), P(A, B, H), P(0, B, H)], color="muted", k=0.85)
    b.region([P(A, 0, 0), P(A, B, 0), P(A, B, H), P(A, 0, H)], color="muted", k=0.75)
    b.region([P(0, 0, 0), P(A, 0, 0), P(A, 0, H), P(0, 0, H)], color="accent", k=0.85, edge="accent")
    for i in range(4):
        b.segment(top[i], top[(i + 1) % 4], color="ink", width=style.VECTOR)
        b.segment(top[i], bottom[i], color="ink", width=style.VECTOR, dash="dashed" if i == 3 else "solid")
    b.segment(bottom[0], bottom[1], color="ink", width=style.VECTOR)
    b.segment(bottom[1], bottom[2], color="ink", width=style.VECTOR)
    b.segment(bottom[2], bottom[3], color="ink", width=style.VECTOR, dash="dashed")
    b.segment(bottom[3], bottom[0], color="ink", width=style.VECTOR, dash="dashed")
    b.brace((A, -0.8), (0, -0.8), "30 - 2x", size="footnotesize")
    b.label(((P(A, 0, 0)[0] + P(A, B, 0)[0]) / 2 + 0.6, (P(A, 0, 0)[1] + P(A, B, 0)[1]) / 2 - 0.4), "20 - 2x",
            pos="below right", size="footnotesize")
    b.brace((-0.8, 0), (-0.8, H), "x", size="footnotesize")
    b.caption = "the box"
