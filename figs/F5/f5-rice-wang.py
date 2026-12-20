"""F5, Chapter 7, fig:rice-wang. The four counter tiles and their tiling of 8 rows of 4 tiles.

A tile is (N, E, S, W): the tile with south colour b and east colour c has north colour b xor c and west colour
b and c (f5rice.counter_tiles). f5rice.counter_tiling fills the rectangle with the bottom edge 0000 and the carry 1
on every east edge of the last column, row 0 at the bottom. The program checks that the north edges of row r read
r + 1 in binary, and that each edge shared by two tiles gets one colour. An edge of colour 1 is shaded.
"""

from f5rice import counter_tiles, counter_tiling

from mhb.figlib import FULL, figure, tint

TILES = counter_tiles()
ROWS, COLS = 8, 4
GRID = counter_tiling(ROWS, COLS)
for r, row in enumerate(GRID):
    assert int("".join(TILES[i][0] for i in row), 2) == r + 1
    assert all(TILES[row[k]][1] == TILES[row[k + 1]][3] for k in range(COLS - 1))
    if r:
        assert all(TILES[row[k]][2] == TILES[GRID[r - 1][k]][0] for k in range(COLS))

ALT = ("Left, four square tiles, each cut by its diagonals into four triangles marked 0 or 1, the 1s shaded: "
       "north 0, east 0, south 0, west 0; north 1, east 1, south 0, west 0; north 1, east 0, south 1, west 0; north "
       "0, east 1, south 1, west 1. Right, a rectangle of 8 rows of 4 such tiles, bottom edge 0000 and a carry 1 "
       "entering on the right of every row. Beside each row the number that its north edges spell: 1 to 8 from the "
       "bottom up.")


def tile(c, x, y, s, t, digits=True):
    """The tile t with its lower left corner at (x, y) and side s."""
    n, e, so, w = t
    m = (x + s / 2, y + s / 2)
    tri = {"n": [(x, y + s), (x + s, y + s), m], "e": [(x + s, y + s), (x + s, y), m],
           "s": [(x + s, y), (x, y), m], "w": [(x, y), (x, y + s), m]}
    for side, col in zip("nesw", (n, e, so, w)):
        c.path(tri[side], closed=True, color="light", width=0.3,
               fill=tint("accent", 0.55) if col == "1" else "white")
    c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], closed=True, color="ink", width=0.5)
    if digits:
        d = s * 0.32
        for (dx, dy), col in zip(((0, d), (d, 0), (0, -d), (-d, 0)), (n, e, so, w)):
            c.label((m[0] + dx, m[1] + dy), col, pos="center", size="tiny")


@figure("f5-rice-wang", size=(FULL, 2.6), alt=ALT)
def wang(c):
    s = 0.4
    c.view(-0.1, 6.0, -0.45, ROWS * s + 0.1)
    for k, t in enumerate(TILES):
        x, y = (k % 2) * 0.9, ROWS * s - 1.4 - (k // 2) * 0.9
        tile(c, x, y, 0.65, t)
    x0 = 2.6
    for r, row in enumerate(GRID):
        for k, i in enumerate(row):
            tile(c, x0 + k * s, r * s, s, TILES[i], digits=False)
        c.label((x0 + COLS * s + 0.05, r * s + s / 2), "1", pos="right", size="tiny", color="accent")
        c.label((x0 + COLS * s + 0.45, r * s + s / 2), str(r + 1), pos="right", size="scriptsize")
    for k in range(COLS):
        c.label((x0 + k * s + s / 2, 0), "0", pos="below", size="tiny", color="muted")
