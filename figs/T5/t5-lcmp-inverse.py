"""T5, Chapter 2, fig:lcmp-inverse. The number of correct digits of 1/3 in Z_5 after each step of two methods.

The program runs w -> w(2 - 3w) from w = 2 and counts the correct digits, and it finds the digits one by one.
"""

from math import log2

from mhb.figlib import WIDE, figure

BIG = 5 ** 200


def correct(w):
    d, n = (3 * w - 1) % BIG, 0
    while d % 5 ** (n + 1) == 0:
        n += 1
    return n


DOUBLE, w = [], 2
for step in range(7):
    DOUBLE.append(correct(w))
    w = w * (2 - 3 * w) % BIG
assert DOUBLE == [1, 2, 4, 8, 16, 32, 64]
SINGLE, x = [], 2
for step in range(7):
    SINGLE.append(correct(x))
    n = step + 1
    x = next(x + d * 5 ** n for d in range(5) if (3 * (x + d * 5 ** n) - 1) % 5 ** (n + 1) == 0)
assert SINGLE == [1, 2, 3, 4, 5, 6, 7]

ALT = ("A chart with the step 0 to 6 on the horizontal axis and the number of correct digits 1 to 64 on a vertical "
       "axis with equal steps for each factor 2. One row of points is 1, 2, 4, 8, 16, 32, 64 on a straight line. "
       "The other is 1, 2, 3, 4, 5, 6, 7 on a flat curve.")


@figure("t5-lcmp-inverse", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.3, 7.3, -1.35, 6.9)
    for k in range(7):
        c.segment((0, k), (6.0, k), color="light", width=0.4)
        c.label((-0.2, k), str(2 ** k), pos="left", size="scriptsize", gap=0)
        c.label((k, -0.4), str(k), pos="center", size="scriptsize", gap=0)
    c.segment((0, 0), (6.5, 0), color="ink", width=0.6)
    c.segment((0, 0), (0, 6.4), color="ink", width=0.6)
    a = [(i, log2(n)) for i, n in enumerate(DOUBLE)]
    b = [(i, log2(n)) for i, n in enumerate(SINGLE)]
    c.polyline(a, color="accent", width=1.0)
    c.polyline(b, color="muted", width=0.8, dash="dashed")
    for p in a:
        c.point(p, color="accent", r=2.0)
    for p in b[2:]:
        c.point(p, color="muted", r=2.0)
    c.label((6.15, 6.0), "64", pos="right", size="scriptsize", color="accent", gap=0)
    c.label((6.15, log2(7)), "7", pos="right", size="scriptsize", color="muted", gap=0)
    c.text((3.2, -1.1), "step", size="footnotesize", gap=0)
    c.text((0.1, 6.7), "correct digits", pos="right", size="footnotesize", gap=0)
