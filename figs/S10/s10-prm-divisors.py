"""S10, Chapter 7, fig:prm-divisors. The divisors of 72 = 2^3 x 3^2 in a table: the rows are 1, 2, 4, 8 (the
powers of 2 up to 2^3) and the columns are 1, 3, 9 (the powers of 3 up to 3^2). Each cell is a product, and the 12
cells are all the divisors of 72."""

from mhb.figlib import figure, tint

K = 0.55
ROWS = [1, 2, 4, 8]
COLS = [1, 3, 9]
N = 72


@figure("s10-prm-divisors", size=(2.6, 2.9), alt="A table with a times sign in the corner. The column heads are 1, 3 and 9. The row heads are 1, 2, 4 and 8. The cells hold the products: 1, 3, 9; 2, 6, 18; 4, 12, 36; 8, 24, 72. These 12 numbers are all the divisors of 72.")
def table(c):
    cells = sorted(r * s for r in ROWS for s in COLS)
    assert cells == [d for d in range(1, N + 1) if N % d == 0] and len(cells) == 12
    c.label((0, 0), r"\times", pos="center", size="small")
    for j, s in enumerate(COLS):
        c.label(((j + 1) * K, 0), str(s), pos="center", size="small")
    for i, r in enumerate(ROWS):
        y = -(i + 1) * K
        c.label((0, y), str(r), pos="center", size="small")
        for j, s in enumerate(COLS):
            x = (j + 1) * K
            fill = tint("accent", 0.75) if r * s == N else "white"
            c.polygon([(x - K / 2, y - K / 2), (x + K / 2, y - K / 2), (x + K / 2, y + K / 2), (x - K / 2, y + K / 2)],
                      fill=fill, color="muted", width=0.4)
            c.label((x, y), str(r * s), pos="center", size="small")
    c.path([(K / 2, K / 2), (K / 2, -(len(ROWS) + 0.5) * K)], color="ink", width=0.7)
    c.path([(-K / 2, -K / 2), ((len(COLS) + 0.5) * K, -K / 2)], color="ink", width=0.7)
