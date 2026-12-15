"""S15, Chapter 6, fig:zp-frame (04-zp-problems.md).

A picture of 30 cm by 20 cm in a frame of the same width x on all four sides. The frame has the same area as the
picture: (30 + 2x)(20 + 2x) = 1200. The answer is x = 5, so the outer rectangle is 40 cm by 30 cm. The program checks
the equation and that the frame area is 600.
"""

from mhb.figlib import WIDE, figure, style

W, H, X = 30, 20, 5
assert (W + 2 * X) * (H + 2 * X) == 2 * W * H
assert X ** 2 + 25 * X - 150 == 0 and (-30) ** 2 + 25 * (-30) - 150 == 0
assert (W + 2 * X) * (H + 2 * X) - W * H == W * H


@figure("s15-zp-frame", size=(WIDE, 2.6), alt="A rectangle of 30 by 20 centimetres, the picture, inside a larger rectangle. The band between them is the frame, shaded, with the same width x on all four sides.")
def frame(c):
    outer = [(-X, -X), (W + X, -X), (W + X, H + X), (-X, H + X)]
    inner = [(0, 0), (W, 0), (W, H), (0, H)]
    c.region(outer, color="accent", edge="accent")
    c.polygon(inner, fill="white", color="ink", width=style.VECTOR)
    c.label((W / 2, H / 2), "picture", pos="center", math=False)
    c.brace((0, 2.0), (W, 2.0), "30")
    c.brace((W - 2.0, 0), (W - 2.0, H), "20")
    c.brace((8, H), (8, H + X), "x")
    c.brace((W, H / 2), (W + X, H / 2), "x")
    c.brace((-X - 0.6, -X), (-X - 0.6, H + X), "20 + 2x")
    c.brace((W + X, -X - 0.6), (-X, -X - 0.6), "30 + 2x")
