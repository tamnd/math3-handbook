"""F2, Chapter 4, fig:psc-tiles. A set of three tiles, each with a colour on each edge, and a tiling of a square of
4 by 4 cells by them. The cell (x, y) carries the tile with the index (x + y) mod 3.

The program checks the tiling: along each inner edge the two cells have the same colour, and each tile is used.
"""

from mhb.figlib import figure

COLS = ["series1", "series2", "series3"]
NAMES = ["a", "b", "c"]
# tile i: (north, east, south, west), as indices into COLS
TILES = [((i + 1) % 3, i, i, (i - 1) % 3) for i in range(3)]
N = 4
GRID = {(x, y): (x + y) % 3 for x in range(N) for y in range(N)}
for (x, y), i in GRID.items():
    if x + 1 < N:
        assert TILES[i][1] == TILES[GRID[(x + 1, y)]][3]
    if y + 1 < N:
        assert TILES[i][0] == TILES[GRID[(x, y + 1)]][2]
assert set(GRID.values()) == {0, 1, 2}

ALT = ("Left: three square tiles t1, t2, t3. Each is cut by its diagonals into four triangles, one for each edge, "
       "and each triangle has one of three colours, named a, b and c. Tile t1 has b on top, a on the right, a below "
       "and c on the left. Tile t2 has c, b, b, a, and tile t3 has a, c, c, b, in the same order. Right: a square of "
       "4 by 4 cells covered by these tiles in diagonal stripes, so that the triangles on the two sides of each inner "
       "edge have the same colour.")


def tile(c, x, y, s, i, letters=True, size="scriptsize"):
    n, e, so, w = TILES[i]
    m = (x + s / 2, y + s / 2)
    tris = [(n, [(x, y + s), (x + s, y + s), m]), (e, [(x + s, y + s), (x + s, y), m]),
            (so, [(x + s, y), (x, y), m]), (w, [(x, y), (x, y + s), m])]
    offs = [(0, 0.32), (0.32, 0), (0, -0.32), (-0.32, 0)]
    for (k, pts), (ox, oy) in zip(tris, offs):
        c.region(pts, color=COLS[k], k=0.55, edge="white", width=0.4)
        if letters:
            c.label((m[0] + ox * s, m[1] + oy * s), NAMES[k], pos="center", size=size, color="ink")
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="ink", width=0.5)


@figure("f2-psc-tiles", size=(4.3, 1.85), alt=ALT)
def tiles(c):
    W, H = (4.3 - 0.12) * 2.54, (1.85 - 0.12) * 2.54
    c.view(0, W, 0, H)
    s = 1.3
    for i in range(3):
        x = 0.2 + i * (s + 0.45)
        tile(c, x, H / 2 - s / 2 + 0.2, s, i, size="footnotesize")
        c.label((x + s / 2, H / 2 - s / 2 - 0.2), f"t_{i + 1}", pos="center", size="small")
    g = 1.05
    x0 = 0.2 + 3 * (s + 0.45) + 0.7
    y0 = (H - N * g) / 2
    for (x, y), i in GRID.items():
        tile(c, x0 + x * g, y0 + y * g, g, i)
