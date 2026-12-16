"""F3, Chapter 3, fig:wo-lex-plane. omega times omega in lexicographic order.

The pair (m, n) is drawn at column n of row m, row 0 on top. In lexicographic order (m, n) < (m', n') when m < m', or
m = m' and n < n'. So the order runs along a row to the right, through infinitely many points, and only then goes to
the next row. The program numbers the drawn points in this order and checks that row m starts after all of row m - 1.
"""

from mhb.figlib import FULL, figure

ROWS, COLS = 4, 6
PTS = [(m, n) for m in range(ROWS) for n in range(COLS)]
assert PTS == sorted(PTS)                         # Python compares tuples lexicographically
assert all(PTS.index((m, 0)) > PTS.index((m - 1, n)) for m in range(1, ROWS) for n in range(COLS))

ALT = ("A grid of dots with four rows and six columns, followed in each row by three small dots. Row m is marked on "
       "the left, from row 0 at the top. Arrows run along each row to the right. A dashed arrow goes from the end of "
       "each row, after its three small dots, back to the start of the next row. The pairs (0, 0), (0, 1), (1, 0) "
       "are marked.")


@figure("f3-wo-lex-plane", size=(FULL * 0.75, 1.8), alt=ALT)
def lex_plane(c):
    for m in range(ROWS):
        y = -0.8 * m
        c.label((-0.4, y), f"m = {m}", pos="left", size="small")
        for n in range(COLS):
            c.point((n, y), r=1.6)
            if n:
                c.arrow((n - 1 + 0.15, y), (n - 0.15, y), color="muted", width=0.4)
        for k in range(3):
            c.point((COLS + 0.1 + 0.3 * k, y), r=0.7)
        if m + 1 < ROWS:
            c.arrow((COLS + 0.9, y - 0.1), (0.15, y - 0.7), color="accent", dash="dashed", width=0.4)
    c.label((0, 0), "(0, 0)", pos="above", size="small")
    c.label((1, 0), "(0, 1)", pos="above", size="small")
    c.label((0, -0.8), "(1, 0)", pos="below", size="small")
