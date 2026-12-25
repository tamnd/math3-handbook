"""F9, Chapter 6, fig:cnch-opening. A condition as a finite part of a table with omega_2 rows and omega columns."""

from mhb.figlib import FULL, figure, tint

ROWS = ["0", "1", "2", None, r"\omega", r"\omega + 1", None, r"\omega_1", None]   # None is a gap
COLS = 9
P = {(0, 0): 1, (0, 4): 0, (1, 0): 1, (1, 3): 0, (2, 6): 1, (4, 0): 1, (4, 3): 1, (5, 1): 0, (7, 5): 1}
MARKED = [(1, 3), (4, 3)]
assert len(P) == 9                                             # the caption says nine
assert MARKED[0][1] == MARKED[1][1] and [P[m] for m in MARKED] == [0, 1]
assert all(ROWS[r] is not None and k < COLS for r, k in P)
DX, DY = 0.62, 0.46

ALT = ("A table of empty cells. The rows have the labels 0, 1, 2, omega, omega + 1 and omega_1, with vertical dots "
       "between them, and the columns have the labels 0 to 8 and then dots. Nine cells hold a zero or a one. Two "
       "cells in column 3 are shaded: the one in row 1 holds 0, and the one in row omega holds 1.")


@figure("f9-cnch-opening", size=(FULL * 0.95, 2.6), alt=ALT)
def opening(c):
    for k in range(COLS):
        c.label((k * DX, 0.55), str(k), pos="center", size="scriptsize", color="muted")
    c.label((COLS * DX, 0.55), r"\cdots", pos="center", size="scriptsize", color="muted")
    c.label((COLS * DX + 0.5, 0.55), r"n < \omega", pos="right", size="footnotesize")
    for r, name in enumerate(ROWS):
        y = -r * DY
        if name is None:
            c.label((-0.75, y), r"\vdots", pos="center", size="scriptsize", color="muted")
            c.label((4 * DX, y), r"\vdots", pos="center", size="scriptsize", color="muted")
            continue
        c.label((-0.75, y), name, pos="center", size="footnotesize")
        for k in range(COLS):
            on = (r, k) in MARKED
            x0, x1, y0, y1 = (k - 0.5) * DX, (k + 0.5) * DX, y - DY / 2, y + DY / 2
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", width=0.4,
                      fill=tint("accent", 0.78) if on else None)
        for k in range(COLS):
            if (r, k) in P:
                c.label((k * DX, y), str(P[r, k]), pos="center", size="footnotesize",
                        color="accent" if (r, k) in MARKED else "ink")
        c.label((COLS * DX, y), r"\cdots", pos="center", size="scriptsize", color="muted")
    c.label((-1.35, -4 * DY), r"\alpha < \omega_2", pos="left", size="footnotesize")
    a, b = -1 * DY, -4 * DY
    x = COLS * DX + 0.35
    for y in (a, b):
        c.segment((x, y), (x + 0.2, y), color="accent", width=0.8)
    c.segment((x + 0.2, a), (x + 0.2, b), color="accent", width=0.8)
    c.text((x + 0.25, (a + b) / 2), "two different rows", pos="right", size="scriptsize", color="accent")
