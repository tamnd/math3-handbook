"""S18, Chapter 11, fig:lsc-energy (04-lsc-earthquakes.md).

Energy blocks: one block for magnitude M, 32 blocks (a 4 by 8 rectangle) for M + 1, and a 32 by 32 square of 1024
blocks for M + 2. Since 10^1.5 = 31.6 and 10^3 = 1000.
"""
from mhb.figlib import FULL, figure

assert abs(10 ** 1.5 - 31.62) < 0.01 and 32 * 32 == 1024 and abs(10 ** 3 / 1024 - 1) < 0.03


def blocks(c, x0, nx, ny, step=1.0):
    c.region([(x0, 0), (x0 + nx, 0), (x0 + nx, ny), (x0, ny)], color="accent", k=0.75, edge="accent")
    for i in range(1, nx):
        c.segment((x0 + i, 0), (x0 + i, ny), color="accent", width=0.15)
    for j in range(1, ny):
        c.segment((x0, j), (x0 + nx, j), color="accent", width=0.15)


@figure("s18-lsc-energy", size=(FULL, 1.3), aspect="equal", alt="Energy as blocks. On the left, one small block labelled M. In the middle, a rectangle of 4 by 8 blocks labelled M plus 1, 32 blocks. On the right, a large square of 32 by 32 blocks labelled M plus 2, 1024 blocks, about 1000.")
def fig(c):
    blocks(c, 0, 1, 1)
    c.text((0.5, 0), "$M$: 1", pos="below", size="scriptsize")
    blocks(c, 12, 4, 8)
    c.text((14, 0), "$M+1$: 32", pos="below", size="scriptsize")
    blocks(c, 25, 32, 32)
    c.text((41, 0), "$M+2$: $32 \\cdot 32 = 1024$", pos="below", size="scriptsize")
    c.view(-3, 59, -4, 33)
