"""N16, Chapter 6, fig:gkm-extension. The natural extension of the Gauss map on the square.

The map is (x, y) -> (1/x - k, 1/(k + y)) with k = floor(1/x). The program asserts for points in the strips
k = 1, 2, 3 that the image lies in the strip a_1(y) = k, that density times area is kept (the density is
1/(1 + xy)^2 and the Jacobian 1/(x (k + y))^2), and that a strip and its image have the measure log2((k+1)^2/(k(k+2))).
"""

import math

from mhb.figlib import FULL, figure


def image(x, y):
    k = int(1 / x)
    return 1 / x - k, 1 / (k + y)


def measure(x0, x1, y0, y1):
    """The measure of a rectangle: the density 1/(1 + xy)^2 has the double integral log(1 + xy)."""
    return sum(s * math.log2(1 + x * y) for s, x, y in ((1, x1, y1), (-1, x0, y1), (-1, x1, y0), (1, x0, y0)))


for k in (1, 2, 3):
    law = math.log2((k + 1) ** 2 / (k * (k + 2)))
    assert abs(measure(1 / (k + 1), 1 / k, 0, 1) - law) < 1e-12
    assert abs(measure(0, 1, 1 / (k + 1), 1 / k) - law) < 1e-12
    for i in range(1, 10):
        for j in range(1, 10):
            x, y = 1 / (k + i / 10), j / 10
            u, v = image(x, y)
            assert 1 / (k + 1) < v < 1 / k and abs(u - i / 10) < 1e-9
            assert abs((1 + u * v) ** -2 / (x * (k + y)) ** 2 - (1 + x * y) ** -2) < 1e-9

ALT = ("Two unit squares with curves that fall from the upper left to the lower right. In the left square three "
       "upright strips are shaded and numbered 1, 2 and 3 from right to left. In the right square three level strips "
       "are shaded and numbered 1, 2 and 3 from top to bottom.")


@figure("n16-gkm-extension", size=(FULL * 0.92, 2.35), panels=2, alt=ALT)
def extension(left, right):
    for c, flip, name in ((left, False, "a_1(x)"), (right, True, "a_1(y)")):
        for k, tint in ((1, 0.55), (2, 0.72), (3, 0.86)):
            box = [(1 / (k + 1), 0), (1 / k, 0), (1 / k, 1), (1 / (k + 1), 1)]
            c.region([(q, p) if flip else (p, q) for p, q in box], color="accent", k=tint)
        for s in (0.05, 0.15, 0.3, 0.5, 0.75):
            c.function(lambda x, s=s: s / x, s, 1, n=80, color="muted", width=0.6)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
        for t, lab in ((0, "0"), (1 / 4, r"\tfrac14"), (1 / 3, r"\tfrac13"), (1 / 2, r"\tfrac12"), (1, "1")):
            if t != 1 / 4 or not flip:  # on the vertical axis the labels 1/4 and 1/3 would touch
                c.label((0, t) if flip else (t, 0), lab, pos="left" if flip else "below", size="scriptsize", gap=2.5)
        for k in (1, 2, 3):
            mid = (1 / k + 1 / (k + 1)) / 2
            c.label((1, mid) if flip else (mid, 1), str(k), pos="right" if flip else "above", size="footnotesize",
                    gap=2.5)
        c.label((1.1, 1) if flip else (0.12, 1), name, pos="above" if flip else "above", size="footnotesize", gap=2.5)
        c.label((1, 0) if flip else (0.78, 0), "x", pos="below", size="footnotesize", gap=3)
        c.label((0, 0.8) if flip else (0, 1), "y", pos="left", size="footnotesize", gap=3)
