"""S21, Chapter 4, fig:pas-hockey. Rows 0 to 6 of Pascal's triangle. The numbers 1, 3, 6, 10 in place 2 of rows 2 to 5
form the handle of a hockey stick, and their sum 20 in row 6 is the blade."""

from math import comb

from mhb.figlib import FULL, figure

N = 6
DX, DY = 0.62, 0.5
K, TOP = 2, 5


def at(n, k):
    return ((k - n / 2) * DX, -n * DY)


@figure("s21-pas-hockey", size=(FULL * 0.6, 2.0), alt="Rows 0 to 6 of Pascal's triangle. The numbers 1, 3, 6 and 10 run down and to the left in a slanted line, from the last number of row 2 to row 5, inside a long box. The number 20 in row 6, below and to the right of the 10, is in a small box. Together the two boxes look like a hockey stick.")
def hockey(c):
    handle = [(n, K) for n in range(K, TOP + 1)]
    blade = (TOP + 1, K + 1)
    assert sum(comb(n, k) for n, k in handle) == comb(*blade) == 20
    for n in range(N + 1):
        for k in range(n + 1):
            hot = (n, k) in handle or (n, k) == blade
            c.label(at(n, k), str(comb(n, k)), pos="center", size="small", color="accent" if hot else "ink")
    (x0, y0), (x1, y1) = at(K, K), at(TOP, K)
    ux, uy = (x1 - x0), (y1 - y0)
    L = (ux * ux + uy * uy) ** 0.5
    ux, uy = ux / L, uy / L
    nx, ny = -uy, ux
    w, e = 0.2, 0.25
    corners = [(x0 - e * ux + w * nx, y0 - e * uy + w * ny), (x1 + e * ux + w * nx, y1 + e * uy + w * ny),
               (x1 + e * ux - w * nx, y1 + e * uy - w * ny), (x0 - e * ux - w * nx, y0 - e * uy - w * ny)]
    c.path(corners, color="accent", width=1.0, closed=True)
    bx, by = at(*blade)
    c.rounded_rect(bx - 0.26, by - 0.19, bx + 0.26, by + 0.19, 0.08, color="accent", width=1.0)
