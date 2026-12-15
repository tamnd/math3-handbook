"""S20, Chapter 3, fig:gau-gnomons (04-gau-odd.md).

(a) The L-shape number k (k = 0..4) holds the unit cells (x, y) with max(x, y) = k: 2k + 1 cells. The five
L-shapes fill a 5 by 5 square. (b) The L-shape number k (k = 1..4) holds the cells of the k by (k + 1) rectangle
(k columns, k + 1 rows) that are not in the (k - 1) by k rectangle: 2k cells. They fill a 4 by 5 rectangle.
Neighbour L-shapes alternate between two tints.
"""
from mhb.figlib import FULL, figure

odd = [{(x, y) for x in range(5) for y in range(5) if max(x, y) == k} for k in range(5)]
assert [len(g) for g in odd] == [1, 3, 5, 7, 9] and len(set().union(*odd)) == 25


def rect(k):
    return {(x, y) for x in range(k) for y in range(k + 1)}


even = [rect(k) - rect(k - 1) for k in range(1, 5)]
assert [len(g) for g in even] == [2, 4, 6, 8] and set().union(*even) == rect(4) and len(rect(4)) == 20


def draw(c, groups, labels):
    for i, g in enumerate(groups):
        for x, y in g:
            c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent",
                     k=0.45 if i % 2 == 0 else 0.85, edge="ink")
        x, y = max(g)            # the corner cell of the L-shape at the top right
        c.label((x + 0.5, y + 0.5), labels[i], pos="center", size="footnotesize")


@figure("s20-gau-gnomons", size=(FULL, 2.2), panels=2, alt="Left: a square of 5 by 5 cells built from L-shapes of 1, 3, 5, 7 and 9 cells in two alternating shades. Right: a rectangle of 4 columns and 5 rows built from L-shapes of 2, 4, 6 and 8 cells.")
def gnomons(a, b):
    draw(a, odd, ["1", "3", "5", "7", "9"])
    a.caption = "$1 + 3 + 5 + 7 + 9 = 5^2$"
    draw(b, even, ["2", "4", "6", "8"])
    b.caption = "$2 + 4 + 6 + 8 = 4 \\cdot 5$"
