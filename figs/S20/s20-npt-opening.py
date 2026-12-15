"""S20, Chapter 1, fig:npt-opening (index.md).

Figure n of the pattern is the diamond of unit tiles with centres (x, y), |x| + |y| <= n - 1. The program counts the
tiles of the first four figures, asserts the counts 1, 5, 13, 25 and the rule 2n^2 - 2n + 1, and draws the diamonds
side by side with their counts below.
"""
from mhb.figlib import FULL, figure


def tiles(n):
    return [(x, y) for x in range(-n + 1, n) for y in range(-n + 1, n) if abs(x) + abs(y) <= n - 1]


counts = [len(tiles(n)) for n in range(1, 5)]
assert counts == [1, 5, 13, 25]
assert all(len(tiles(n)) == 2 * n * n - 2 * n + 1 for n in range(1, 12))

GAP = 1.6
centres, x = [], 0.0
for n in range(1, 5):
    x += (2 * n - 1) / 2
    centres.append(x)
    x += (2 * n - 1) / 2 + GAP


@figure("s20-npt-opening", size=(FULL * 0.9, 1.9), alt="Four figures made of square tiles, each a diamond. Figure 1 is one tile, figure 2 has 5 tiles in a plus shape, figure 3 has 13 tiles and figure 4 has 25 tiles. Each figure adds a ring of tiles around the one before it.")
def opening(c):
    for n, cx in zip(range(1, 5), centres):
        for (tx, ty) in tiles(n):
            ring = abs(tx) + abs(ty)
            k = 0.55 if ring == n - 1 and n > 1 else 0.8
            x0, y0 = cx + tx - 0.5, ty - 0.5
            c.region([(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 1), (x0, y0 + 1)], color="accent", k=k, edge="ink")
        c.text((cx, -4.2), f"figure {n}", pos="center", size="footnotesize")
        c.label((cx, -5.0), str(counts[n - 1]), pos="center", size="footnotesize", color="accent")
