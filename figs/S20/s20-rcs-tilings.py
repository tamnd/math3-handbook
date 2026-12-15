"""S20, Chapter 7, fig:rcs-tilings (03-rcs-counting.md).

The tilings of a 1 x 5 strip with squares and dominoes, found by a short search: F_6 = 8 of them. The five that start
with a square are in the left column and the three that start with a domino are in the right column. Squares are light
and dominoes are darker.
"""
from mhb.figlib import FULL, figure


def tilings(n):
    if n == 0:
        return [[]]
    out = []
    for s in (1, 2):
        if s <= n:
            out += [[s] + rest for rest in tilings(n - s)]
    return out


T = tilings(5)
LEFT = [t for t in T if t[0] == 1]
RIGHT = [t for t in T if t[0] == 2]
assert len(T) == 8 and len(LEFT) == 5 and len(RIGHT) == 3
GAP = 0.45


def strip(c, x0, y0, t):
    x = x0
    for s in t:
        c.region([(x, y0), (x + s, y0), (x + s, y0 + 1), (x, y0 + 1)], color="accent",
                 k=0.85 if s == 1 else 0.45, edge="ink", width=0.6)
        x += s


@figure("s20-rcs-tilings", size=(FULL * 0.7, 1.6), alt="Eight strips of five cells each, in two columns. In the left column are the five tilings that start with a square, and in the right column the three tilings that start with a domino. Squares are light and dominoes are darker.")
def tilings_fig(c):
    for i, t in enumerate(LEFT):
        strip(c, 0, -i * (1 + GAP), t)
    for i, t in enumerate(RIGHT):
        strip(c, 7, -i * (1 + GAP), t)
