"""A3, Chapter 11, fig:pres-braids. The braid relation s1 s2 s1 = s2 s1 s2 on three strands.

A braid is read from top to bottom. In the generator s_i the strand in place i crosses over the strand in place i + 1
and the two swap places. The program follows the three strands through both words, checks that each word ends with
the strands in the order 3, 2, 1, and checks that the same pairs of strands cross, with the same strand on top: strand
1 over 2, 1 over 3 and 2 over 3. Each strand keeps one colour.
"""

from mhb.figlib import FULL, figure

COL = {1: "series1", 2: "series2", 3: "series3"}


def follow(word):
    order = [1, 2, 3]
    over = []
    for i in word:
        a, b = order[i - 1], order[i]
        over.append((a, b))
        order[i - 1], order[i] = b, a
    return order, over


L, LO = follow([1, 2, 1])
R, RO = follow([2, 1, 2])
assert L == R == [3, 2, 1]
assert sorted(LO) == sorted(RO) == [(1, 2), (1, 3), (2, 3)]

ALT = ("Two braids on three strands, read from top to bottom, side by side. Left: sigma 1, then sigma 2, then sigma 1. "
       "Right: sigma 2, then sigma 1, then sigma 2. In each crossing the strand from the left passes over. Both braids "
       "end with the strands in reverse order, and in both the first strand passes over the other two and the second "
       "strand passes over the third.")


def bend(x0, x1, y0, y1, n=24):
    import math
    pts = []
    for k in range(n + 1):
        t = k / n
        s = (1 - math.cos(math.pi * t)) / 2
        pts.append((x0 + (x1 - x0) * s, y0 + (y1 - y0) * t))
    return pts


def braid(c, word, name):
    h = 0.85
    order = [1, 2, 3]
    for step, i in enumerate(word):
        y0, y1 = -step * h, -(step + 1) * h
        for place in (1, 2, 3):
            if place in (i, i + 1):
                continue
            c.segment((place, y0), (place, y1), color=COL[order[place - 1]], width=1.4)
        a, b = order[i - 1], order[i]
        under = bend(i + 1, i, y0, y1)
        m = len(under) // 2
        c.path(under[: m - 4], color=COL[b], width=1.4)
        c.path(under[m + 4:], color=COL[b], width=1.4)
        c.path(bend(i, i + 1, y0, y1), color=COL[a], width=1.4)
        c.label((0.45, (y0 + y1) / 2), r"\sigma_%d" % i, pos="left", size="footnotesize")
        order[i - 1], order[i] = b, a
    for place in (1, 2, 3):
        c.point((place, 0), r=1.6)
        c.point((place, -len(word) * h), r=1.6)
    c.label((2, -len(word) * h - 0.2), name, pos="below", size="footnotesize")


@figure("a3-pres-braids", size=(FULL, 2.9), panels=2, alt=ALT)
def braids(*cs):
    braid(cs[0], [1, 2, 1], r"\sigma_1 \sigma_2 \sigma_1")
    braid(cs[1], [2, 1, 2], r"\sigma_2 \sigma_1 \sigma_2")
