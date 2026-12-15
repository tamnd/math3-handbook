"""S20, Chapter 6, fig:sig-reverse (02-sig-counting.md).

Two rows of cells: 1, 2, ..., 6 on top (dark) and 6, 5, ..., 1 below (light). Column k holds k and 7 - k, and its
sum 7 stands under it. The six columns give 6 * 7 = 42, twice the sum 21.
"""
from mhb.figlib import FULL, figure

n = 6
top = list(range(1, n + 1))
bot = [n + 1 - k for k in top]
assert all(a + b == 7 for a, b in zip(top, bot)) and n * 7 == 42 == 2 * sum(top)


@figure("s20-sig-reverse", size=(FULL * 0.85, 1.9), alt="Two rows of six cells. The top row has 1, 2, 3, 4, 5, 6 and the bottom row has 6, 5, 4, 3, 2, 1. Under each column is its sum 7. At the right: six columns of 7 make 42, so each row adds up to 21.")
def reverse(c):
    for i in range(n):
        x = 1.0 * i
        for y, v, kk in ((0.5, top[i], 0.5), (-0.5, bot[i], 0.85)):
            c.region([(x - 0.45, y - 0.45), (x + 0.45, y - 0.45), (x + 0.45, y + 0.45), (x - 0.45, y + 0.45)],
                     color="accent", k=kk, edge="ink", width=0.5)
            c.label((x, y), str(v), pos="center")
        c.label((x, -1.25), "7", pos="center", size="small", color="accent")
    c.label((-0.8, 0.5), "a_k", pos="left", size="small")
    c.label((-0.8, -0.5), "a_{7-k}", pos="left", size="small")
    c.label((6.0, 0), r"6 \cdot 7 = 42 = 2 \cdot 21", pos="right", size="small")
