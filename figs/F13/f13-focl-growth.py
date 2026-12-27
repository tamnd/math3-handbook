"""F13, Chapter 2, fig:focl-growth. The bound 2^d of the cut elimination theorem, used three times from height 4."""

import math

from mhb.figlib import FULL, figure

VALUES = [4, 2 ** 4, 2 ** 2 ** 4]
assert VALUES == [4, 16, 65536]


def level(v):
    """How often one takes the logarithm to the base 2 until the value is at most 1 (4 is 2 to the 2 to the 1)."""
    n = 0
    while v > 1:
        v, n = math.log2(v), n + 1
    return n


LEVELS = [level(v) for v in VALUES] + [level(65536) + 1]
assert LEVELS == [2, 3, 4, 5]
TEX = ["4", "16", "65536", r"2^{65536}"]

ALT = ("Four bars that go up by one unit each. The bars stand for cut rank 3, 2, 1 and 0. Over them are the bounds for the "
       "height: 4, 16, 65536 and 2 to the power 65536. The axis on the left counts how often one takes the logarithm to "
       "the base 2 until the value is 1: 2, 3, 4 and 5 times.")


@figure("f13-focl-growth", size=(FULL, 2.3), alt=ALT)
def growth(c):
    W, H = (FULL - 0.12) * 2.54, (2.3 - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, y0, u, b = 2.6, 0.95, 0.72, 1.5
    for i, (lv, t) in enumerate(zip(LEVELS, TEX)):
        x = x0 + 0.5 + i * 2.5
        c.region([(x, y0), (x + b, y0), (x + b, y0 + lv * u), (x, y0 + lv * u)], edge="accent")
        c.label((x + b / 2, y0 + lv * u + 0.28), t, pos="center", size="small", color="accent")
        c.text((x + b / 2, y0 - 0.3), f"cut rank {3 - i}", size="footnotesize")
    c.segment((x0, y0), (W - 0.1, y0), width=0.5)
    c.arrow((x0, y0), (x0, y0 + 5.7 * u), width=0.5)
    for k in range(1, 6):
        c.tick((x0, y0 + k * u), (0, 1))
        c.label((x0 - 0.12, y0 + k * u), str(k), pos="left", size="footnotesize", gap=0)
    for j, t in enumerate(("number of", "logarithms", "down to 1")):
        c.text((1.0, y0 + 3.3 * u - 0.4 * j), t, size="footnotesize", color="muted")
    c.text((x0 + 5.0, 0.18), "each step removes the cuts of the largest rank", size="footnotesize", color="muted")
