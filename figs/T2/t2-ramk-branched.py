"""T2, Chapter 4, fig:ramk-branched. The double covers y^2 = x of the line and Z[i] of Z, side by side.

Left, the points (x, y) with y^2 = x: the real curve, and over x = -1 the pair y = i, -i as hollow points. Right, the
primes of Z[i] over 2, 3, 5, 7, 11 and 13, from the roots of x^2 + 1 modulo p. The program checks both.
"""

import math

from mhb.figlib import FULL, figure, tint

assert all(y ** 2 == -1 for y in (1j, -1j))
PRIMES = [2, 3, 5, 7, 11, 13]
COUNT = {p: sum((r * r + 1) % p == 0 for r in range(p)) for p in PRIMES}
assert COUNT == {2: 1, 3: 0, 5: 2, 7: 0, 11: 0, 13: 2} and (1 + 1j) ** 2 == 2j

ALT = ("Left, the parabola y^2 = x above a line with the points -1, 0 and 1. Its two branches meet over 0, and over -1 "
       "there are two hollow points i and -i. Right, two sheets above the primes 2, 3, 5, 7, 11 and 13. They touch over 2, "
       "carry two points over 5 and 13, and pass through one large hollow point over 3, 7 and 11.")

COL, Y0, H = "accent", 1.9, 0.5
KNOTS = [(0.0, 1.0, 0.25), (1.0, 3.0, H), (3.0, 4.0, 0.0), (4.0, 6.0, H)]


def gap(x):
    for a, b, h in KNOTS:
        if a <= x <= b:
            return h * math.sin(math.pi * (x - a) / (b - a))
    return 0.0


for k, p in enumerate(PRIMES):
    assert (gap(k) > 0.4) == (COUNT[p] == 2)


@figure("t2-ramk-branched", size=(FULL, 2.3), panels=2, alt=ALT)
def plot(left, right):
    c = left
    c.view(-2.0, 3.1, -0.65, 3.35)
    c.segment((-1.8, 0), (2.7, 0), color=tint(COL, 0.45), width=2.0)
    c.label((2.75, 0), "x", pos="right", size="footnotesize")
    ys = [-1.55 + 3.1 * k / 120 for k in range(121)]
    c.curve([(y * y, Y0 + 0.75 * y) for y in ys], color=COL, width=1.1)
    for x, name in ((-1, "-1"), (0, "0"), (1, "1")):
        c.point((x, 0), name, pos="below", color=COL, size="footnotesize")
        low = Y0 - 0.12 if x == 0 else Y0 - 0.9
        c.segment((x, 0.12), (x, low), color=tint(COL, 0.6), width=0.5, dash="dotted")
    c.point((0, Y0), color=COL)
    for s in (1, -1):
        c.point((1, Y0 + 0.75 * s), color=COL)
        c.point((-1, Y0 + 0.75 * s), "i" if s > 0 else "-i", pos="left", color=COL, hollow=True, r=2.0, size="footnotesize")
    c.label((2.3, Y0), "y^2 = x", pos="center", size="footnotesize")
    c = right
    c.view(-0.7, 7.0, -0.65 * 7.7 / 5.1, 3.35 * 7.7 / 5.1)
    y0 = 2.7
    c.segment((-0.5, 0), (5.7, 0), color=tint(COL, 0.45), width=2.0)
    c.label((5.75, 0), r"\mathbb{Z}", pos="right", size="footnotesize")
    c.label((5.75, y0), r"\mathbb{Z}[i]", pos="right", size="footnotesize")
    for s in (1, -1):
        c.curve([(x / 100, y0 + 1.4 * s * gap(x / 100)) for x in range(-50, 571)], color=tint(COL, 0.55), width=1.0)
    for k, p in enumerate(PRIMES):
        c.point((k, 0), str(p), pos="below", color=COL, size="footnotesize")
        c.segment((k, 0.2), (k, y0 - 1.4 * gap(k) - 0.3), color=tint(COL, 0.6), width=0.5, dash="dotted")
        if COUNT[p] == 2:
            for s in (1, -1):
                c.point((k, y0 + 1.4 * s * H), color=COL)
        else:
            c.point((k, y0), color=COL, hollow=COUNT[p] == 0, r=1.7 if p == 2 else 3.2)
