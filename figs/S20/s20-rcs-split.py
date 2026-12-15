"""S20, Chapter 7, fig:rcs-split (03-rcs-counting.md).

A strip of length m + n = 7 with the cut after cell m = 4 (dashed line). Left: the tiling 1, 2, 1 | 2, 1 has a tile
edge at the cut. Right: the tiling 2, 1, [2], 1, 1 has a domino over the cells 4 and 5, drawn dark. Braces mark the
lengths m and n.
"""
from mhb.figlib import FULL, figure

M, N = 4, 3
A = [1, 2, 1, 2, 1]
B = [2, 1, 2, 1, 1]
assert sum(A) == sum(B) == M + N
edges = lambda t: {sum(t[:i]) for i in range(len(t) + 1)}
assert M in edges(A) and M not in edges(B) and (M - 1) in edges(B) and (M + 1) in edges(B)


def draw(c, t):
    x = 0
    for s in t:
        dark = s == 2 and x < M < x + s
        c.region([(x, 0), (x + s, 0), (x + s, 1), (x, 1)], color="accent",
                 k=0.3 if dark else (0.85 if s == 1 else 0.6), edge="ink", width=0.6)
        x += s
    c.segment((M, -0.35), (M, 1.35), color="ink", dash="dashed", width=1.0)
    c.brace((0, 1.2), (M, 1.2), "m", size="footnotesize")
    c.brace((M, 1.2), (M + N, 1.2), "n", size="footnotesize")


@figure("s20-rcs-split", size=(FULL * 0.9, 1.3), panels=2, alt="Two strips of seven cells, each with a dashed cut after the fourth cell. Braces mark the first four cells as m and the last three as n. In the left strip, the tiles end at the cut. In the right strip, a dark domino covers the fourth and the fifth cell, across the cut.")
def split(a, b):
    draw(a, A)
    draw(b, B)
    a.caption = "the cut is between tiles"
    b.caption = "a domino covers the cut"
