"""S20, Chapter 8, fig:dmn-horses (05-dmn-pitfalls.md).

Horses drawn as discs (72-gons) of radius 0.4 at x = 1, 2, ..., with their numbers. A brace above marks the first n horses
and a brace below marks the last n. (a) n + 1 = 5: the braces overlap on horses 2, 3, 4 (dark discs; the others light). (b) n + 1 = 2:
the braces cover horse 1 and horse 2, and no horse is in both.
"""
import math

from mhb.figlib import FULL, figure


def disc(x, y, r):
    return [(x + r * math.cos(2 * math.pi * t / 72), y + r * math.sin(2 * math.pi * t / 72)) for t in range(72)]


def common(m):
    return set(range(1, m)) & set(range(2, m + 1))


assert common(5) == {2, 3, 4} and common(2) == set()


def draw(c, m):
    for i in range(1, m + 1):
        c.region(disc(i, 0, 0.4), color="accent", k=0.4 if i in common(m) else 0.9, edge="ink")
        c.label((i, 0), str(i), pos="center", size="footnotesize")
    c.brace((0.55, 0.55), (m - 1 + 0.45, 0.55), r"\text{first } n", size="footnotesize")
    c.brace((m + 0.45, -0.55), (1.55, -0.55), r"\text{last } n", size="footnotesize")


@figure("s20-dmn-horses", size=(FULL, 1.5), panels=2, alt="Left: five circles numbered 1 to 5. A brace above covers circles 1 to 4 and a brace below covers circles 2 to 5, so the middle three circles, dark, are in both groups. Right: two circles numbered 1 and 2. The brace above covers circle 1 and the brace below covers circle 2, and no circle is in both.")
def horses(a, b):
    draw(a, 5)
    a.caption = "$n + 1 = 5$"
    draw(b, 2)
    b.caption = "$n + 1 = 2$"
