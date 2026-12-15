"""S20, Chapter 3, fig:gau-bars (03-gau-arith-series.md).

The terms 3, 5, 7, 9, 11, 13 as columns of unit cells (one unit of height is drawn 0.3 high), dark, and the same
terms upside down, light, on top: column k holds a_k + a_{7-k} = 16 cells. The rectangle has 6 * 16 = 96 cells.
"""
from mhb.figlib import FULL, figure

a = [3 + 2 * k for k in range(6)]
H = 0.3
assert a == [3, 5, 7, 9, 11, 13] and all(a[k] + a[5 - k] == 16 for k in range(6)) and sum(a) == 48


@figure("s20-gau-bars", size=(FULL * 0.85, 2.3), alt="Six columns of small cells. The dark parts at the bottom have 3, 5, 7, 9, 11 and 13 cells. Light parts on top have 13, 11, 9, 7, 5 and 3 cells, so each column has 16 cells and the columns fill a rectangle of 6 by 16 cells.")
def bars(c):
    for k in range(6):
        x = 1.0 * k
        for j in range(16):
            dark = j < a[k]
            c.region([(x, j * H), (x + 1, j * H), (x + 1, (j + 1) * H), (x, (j + 1) * H)], color="accent",
                     k=0.45 if dark else 0.88, edge="muted", width=0.4)
        c.path([(x, 0), (x + 1, 0), (x + 1, 16 * H), (x, 16 * H)], closed=True, color="ink")
        c.path([(x, a[k] * H), (x + 1, a[k] * H)], color="ink", width=1.4)
        c.label((x + 0.5, 0), str(a[k]), pos="below", size="small")
        c.label((x + 0.5, 16 * H), str(a[5 - k]), pos="above", size="small")
    c.brace((6.15, 16 * H), (6.15, 0), "16", size="small")
