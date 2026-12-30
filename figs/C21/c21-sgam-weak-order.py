"""C21, Chapter 1, fig:sgam-weak-order. The order of removal matters for weak dominance.

The game has the rows T, M, B and the columns L, R, with the payoffs (1, 1), (0, 0) in row T, (1, 1), (2, 1) in row M
and (0, 0), (2, 1) in row B. The program checks each removal: M weakly dominates T and B; after T goes, R weakly
dominates L; after B goes, L weakly dominates R. It then checks that the cells that are left have the payoffs (2, 1)
in panel (a) and (1, 1) in panel (b).
"""

from mhb.figlib import FULL, figure

ROWS, COLS = ("T", "M", "B"), ("L", "R")
U = {("T", "L"): (1, 1), ("T", "R"): (0, 0), ("M", "L"): (1, 1), ("M", "R"): (2, 1),
     ("B", "L"): (0, 0), ("B", "R"): (2, 1)}


def row_weak(a, b, cols):
    """Row a weakly dominates row b against the columns cols."""
    d = [U[a, c][0] - U[b, c][0] for c in cols]
    return min(d) >= 0 and max(d) > 0


def col_weak(a, b, rows):
    d = [U[r, a][1] - U[r, b][1] for r in rows]
    return min(d) >= 0 and max(d) > 0


assert row_weak("M", "T", COLS) and row_weak("M", "B", COLS)
assert col_weak("R", "L", ("M", "B")) and not col_weak("R", "L", ROWS)
assert col_weak("L", "R", ("T", "M")) and not col_weak("L", "R", ROWS)
LEFT = [(("M", "B"), ("R",)), (("T", "M"), ("L",))]
assert {U[r, c] for r in LEFT[0][0] for c in LEFT[0][1]} == {(2, 1)}
assert {U[r, c] for r in LEFT[1][0] for c in LEFT[1][1]} == {(1, 1)}
ORDER = [("T", "L"), ("B", "R")]          # the row and then the column removed in each panel

ALT = ("Two panels, each a table with the rows T, M, B and the columns L and R. In panel (a) the row T and then the "
       "column L are struck out, and the two cells of the rows M and B in the column R are shaded; both hold (2, 1). "
       "In panel (b) the row B and then the column R are struck out, and the two cells of the rows T and M in the "
       "column L are shaded; both hold (1, 1).")


@figure("c21-sgam-weak-order", size=(FULL, 1.75), panels=2, alt=ALT)
def weak_order(*panels):
    for p, (rows, cols), (gone_r, gone_c) in zip(panels, LEFT, ORDER):
        p.view(-0.9, 4.6, -0.2, 3.6)
        for i, r in enumerate(ROWS):
            for j, c in enumerate(COLS):
                x0, y0 = 2 * j, 2 - i
                if r in rows and c in cols:
                    p.region([(x0, y0), (x0 + 2, y0), (x0 + 2, y0 + 1), (x0, y0 + 1)], color="accent")
                a, b = U[r, c]
                alive = r != gone_r and c != gone_c
                p.label((x0 + 1, y0 + 0.5), f"({a}, {b})", pos="center", color="ink" if alive else "muted")
        for t in range(4):
            p.segment((0, t), (4, t), color="muted", width=0.5)
        for t in (0, 2, 4):
            p.segment((t, 0), (t, 3), color="muted", width=0.5)
        for j, c in enumerate(COLS):
            p.label((2 * j + 1, 3), c, pos="above", gap=3, color="muted" if c == gone_c else "ink")
        for i, r in enumerate(ROWS):
            p.label((0, 2.5 - i), r, pos="left", gap=4, color="muted" if r == gone_r else "ink")
        i = ROWS.index(gone_r)
        p.segment((0.15, 2.5 - i), (3.85, 2.5 - i), color="ink", width=0.7)
        j = COLS.index(gone_c)
        p.segment((2 * j + 1, 0.1), (2 * j + 1, 2.9), color="ink", width=0.7)
        p.caption = f"first ${gone_r}$, then ${gone_c}$"
