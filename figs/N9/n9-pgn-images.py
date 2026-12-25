"""N9, Chapter 4, fig:pgn-images. The image charge for the half-plane, and the Poisson kernel for three heights.

(a) For n = 2 the level sets of G are the circles |y - x^*| = c |y - x|, with center (0, h (c^2 + 1)/(c^2 - 1)) and
radius 2 h c/(c^2 - 1). The levels G = k/20 are in equal steps. (b) P = h/(pi (y^2 + h^2)). The program checks the
circles against the formula of G, and the area 1 below each kernel with the exact tails.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
H = 1.0


def green(p):
    return math.log(math.hypot(p[0], p[1] + H) / math.hypot(p[0], p[1] - H)) / (2 * PI)


def level(k):
    c = math.exp(2 * PI * k / 20)
    m, r = H * (c * c + 1) / (c * c - 1), 2 * H * c / (c * c - 1)
    pts = [(r * math.sin(2 * PI * i / 240), m - r * math.cos(2 * PI * i / 240)) for i in range(241)]
    assert all(abs(green(p) - k / 20) < 1e-9 and p[1] > 0 for p in pts)
    return pts


LEVELS = [level(k) for k in range(1, 6)]


def kernel(h, y):
    return h / (PI * (y * y + h * h))


HEIGHTS = (1.0, 0.5, 0.25)
for h in HEIGHTS:
    n, a = 40000, 20.0
    area = sum(kernel(h, -a + 2 * a * (i + 0.5) / n) for i in range(n)) * 2 * a / n
    assert abs(area + 1 - 2 / PI * math.atan(a / h) - 1) < 1e-6
assert round(kernel(0.25, 0), 2) == 1.27

ALT = ("Two panels. Left: a horizontal line, a charge plus 1 at the point x above it, and a charge minus 1 at the "
       "mirror point x^* below it. Closed curves surround x in the upper half. Right: three bell curves over y with "
       "the same area; the one for the smallest height is the highest and the narrowest.")


@figure("n9-pgn-images", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="equal", alt=ALT)
def draw(a, b):
    a.view(-2.3, 2.3, -1.5, 2.9)
    a.region([(-2.3, -1.5), (2.3, -1.5), (2.3, 0), (-2.3, 0)], color="muted")
    a.segment((-2.3, 0), (2.3, 0), color="ink", width=1.0)
    for pts in LEVELS:
        a.path(pts, color="series1", width=0.8)
    a.helper((0, -H), (0, H))
    a.point((0, H), color="ink", r=2.0)
    a.point((0, -H), color="ink", r=2.0, hollow=True)
    a.label((0, -H), "x^*", pos="right", size="footnotesize", gap=5)
    a.label((0, H), "x", pos="right", size="footnotesize", gap=3)
    b.aspect = "auto"
    b.axes(-2.5, 2.5, 0, 1.35, xlabel="y", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[0.5, 1], over=0.12,
           origin=(-2.5, 0), zero="")
    for h, col, dash in zip(HEIGHTS, ("series1", "series2", "series3"), ("solid", "dashed", "dotted")):
        b.function(lambda y, h=h: kernel(h, y), -2.5, 2.5, n=400, color=col, dash=dash)
    b.label((0.12, kernel(0.25, 0.12)), r"x_2 = \frac14", pos="right", size="footnotesize", color="series3", gap=5)
    b.label((0.33, kernel(0.5, 0.33)), r"x_2 = \frac12", pos="right", size="footnotesize", color="series2", gap=5)
    b.label((1.2, kernel(1, 1.2)), r"x_2 = 1", pos="above right", size="footnotesize", color="series1", gap=4)
