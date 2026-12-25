"""T2, Chapter 11, fig:padl-opening. The solutions of x^2 = 2 modulo 7, 49, 343 and 2401 that start with 3.

Each row shows the seven subclasses of the filled class of the row above. The solutions are found by trying all
residues, and the program checks that exactly one subclass contains solutions of the next congruence.
"""

from mhb.figlib import FULL, figure, tint

ROWS, a = [], 0
for k in range(4):
    cells = [a + d * 7 ** k for d in range(7)]
    good = [c for c in cells if (c * c - 2) % 7 ** (k + 1) == 0]
    assert len(good) == (2 if k == 0 else 1)
    ROWS.append((cells, good[0]))
    a = good[0]
assert [g for _, g in ROWS] == [3, 10, 108, 2166]
for k in range(1, 4):
    sols = [x for x in range(7 ** (k + 1)) if (x * x - 2) % 7 ** (k + 1) == 0]
    assert len(sols) == 2 and [x for x in sols if x % 7 == 3] == [ROWS[k][1]]
assert [cells.index(g) for cells, g in ROWS] == [3, 1, 2, 6]

ALT = ("Four bars, one below the other, each cut into seven cells. The first bar has the cells 0 to 6 with 3 filled, "
       "the second has 3, 10, 17, 24, 31, 38, 45 with 10 filled, the third has 10, 59, 108 and so on with 108 "
       "filled, and the last has seven classes modulo 2401 with 2166 filled. Lines lead from each filled cell to the "
       "two ends of the bar below it.")


@figure("t2-padl-opening", size=(FULL, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.45, 7.05, -5.9, 1.05)
    for k, (cells, good) in enumerate(ROWS):
        y = -1.9 * k
        i = cells.index(good)
        c.polygon([(i, y), (i + 1, y), (i + 1, y + 1), (i, y + 1)], fill=tint("accent", 0.7), color=None)
        for j in range(8):
            c.segment((j, y), (j, y + 1), color="muted", width=0.5)
        for h in (0, 1):
            c.segment((0, y + h), (7, y + h), color="ink", width=0.8)
        for j, v in enumerate(cells):
            c.label((j + 0.5, y + 0.5), str(v), pos="center", size="footnotesize", color="ink")
        c.label((-0.15, y + 0.5), rf"\text{{mod }}{7 ** (k + 1)}", pos="left", size="footnotesize", color="muted")
        if k < 3:
            c.segment((i, y), (0, y - 0.9), color="accent", width=0.6)
            c.segment((i + 1, y), (7, y - 0.9), color="accent", width=0.6)
