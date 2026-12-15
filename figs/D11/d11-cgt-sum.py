"""D11, Chapter 12, fig:cgt-sum. The sum of two subtraction games.

Left: the game G, a heap where a move takes 1 or 2 stones, with positions 0 to 5, and the game H, a heap where a move
takes 1, 2 or 3 stones, with positions 0 to 7; under each position is its Grundy value, n mod 3 and n mod 4. Right:
the positions (x, y) of the sum G + H, x down the rows and y along the columns, each with the nim-sum of the two
values. The cells with 0 are shaded; they are the P-positions of the sum. The method: the program solves the sum by a
search of the game and checks that its P-positions are the cells with 0.
"""

from functools import lru_cache

from mhb.figlib import FULL, figure, tint

GX, GY = 6, 8


@lru_cache(None)
def wins(x, y):
    return any(not wins(x - k, y) for k in (1, 2) if k <= x) or any(not wins(x, y - k) for k in (1, 2, 3) if k <= y)


VAL = [[(x % 3) ^ (y % 4) for y in range(GY)] for x in range(GX)]
assert all(wins(x, y) == (VAL[x][y] != 0) for x in range(GX) for y in range(GY))
assert sum(v == 0 for row in VAL for v in row) == 12

ALT = ("Left: two rows of numbered circles: G with positions 0 to 5 and values 0 1 2 0 1 2 under them, H with positions "
       "0 to 7 and values 0 1 2 3 0 1 2 3. Right: a table of 6 rows and 8 columns of nim-sums; the twelve cells with 0 "
       "are shaded.")


def strip(c, y, n, m, name):
    c.label((-0.45, y), name, pos="center", size="footnotesize")
    for k in range(n):
        c.circle((k * 0.4, y), 0.13, color="ink", width=0.5, fill=tint("accent", 0.55) if k % m == 0 else "white")
        c.label((k * 0.4, y), str(k), pos="center", size="tiny")
        c.label((k * 0.4, y - 0.15), str(k % m), pos="below", size="tiny", color="muted")


@figure("d11-cgt-sum", size=(FULL, 2.5), panels=2, alt=ALT, ratios=(1.0, 1.0), share=False)
def sumfig(left, right):
    strip(left, 0.0, GX, 3, "G")
    strip(left, -0.9, GY, 4, "H")
    s = 0.3
    for x in range(GX):
        right.label((-0.25, -x * s), str(x), pos="center", size="tiny", color="muted")
        for y in range(GY):
            x0, y0 = y * s - s / 2, -x * s - s / 2
            f = tint("accent", 0.55) if VAL[x][y] == 0 else None
            right.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], color="muted", width=0.4, fill=f)
            right.label((y * s, -x * s), str(VAL[x][y]), pos="center", size="scriptsize")
    for y in range(GY):
        right.label((y * s, 0.25), str(y), pos="center", size="tiny", color="muted")
    right.label((-0.25, 0.25), "x \\backslash y", pos="center", size="tiny", color="muted")
