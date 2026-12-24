"""T8, Chapter 4, fig:dlwt-product. The product of [0] + [sqrt2] + [-sqrt2] and [sqrt2] - [0] as a table.

An exponent m*sqrt2 is stored as m. The program computes the cells, finds the cells that cancel, and checks that
[2 sqrt2] - [-sqrt2] is left.
"""

from collections import Counter

from mhb.figlib import figure

ROWS, COLS = [(0, 1), (1, 1), (-1, 1)], [(1, 1), (0, -1)]
CELL = {(i, j): (a + b, s * t) for i, (a, s) in enumerate(ROWS) for j, (b, t) in enumerate(COLS)}
TOTAL = Counter()
for m, s in CELL.values():
    TOTAL[m] += s
LEFT = {m: s for m, s in TOTAL.items() if s}
assert LEFT == {2: 1, -1: -1}


def tex(m, s):
    e = {0: "0", 1: r"\sqrt2", -1: r"-\sqrt2"}.get(m, rf"{m}\sqrt2")
    return ("-" if s < 0 else "") + f"[{e}]"


ALT = ("A table with the rows [0], [sqrt 2], [-sqrt 2] and the columns [sqrt 2] and -[0]. The cells are [sqrt 2], "
       "-[0]; [2 sqrt 2], -[sqrt 2]; [0], -[-sqrt 2]. The cells [sqrt 2] and -[sqrt 2] have a circle, the cells [0] "
       "and -[0] a small upright rectangle. The cells [2 sqrt 2] and -[-sqrt 2] are shaded.")


@figure("t8-dlwt-product", size=(4.25, 2.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.2, 2.05, -3.05, 1.05)
    for j, (m, s) in enumerate(COLS):
        c.label((j + 0.5, 0.5), tex(m, s), pos="center")
    for i, (m, s) in enumerate(ROWS):
        c.label((-0.55, -i - 0.5), tex(m, s), pos="center")
    for (i, j), (m, s) in CELL.items():
        box = [(j, -i), (j + 1, -i), (j + 1, -i - 1), (j, -i - 1)]
        if m in LEFT:
            c.region(box, color="series3", k=0.75)
        c.polygon(box, color="muted", width=0.5)
        c.label((j + 0.5, -i - 0.5), tex(m, s), pos="center")
        x, y = j + 0.87, -i - 0.5
        if m == 1:
            c.point((x, y), color="series1", hollow=True, r=3)
        if m == 0:
            c.polygon([(x - 0.032, y - 0.14), (x + 0.032, y - 0.14), (x + 0.032, y + 0.14), (x - 0.032, y + 0.14)],
                      color="series2", width=0.8)
    c.segment((-1.1, 0), (2, 0), color="ink", width=0.8)
    c.segment((0, 1), (0, -3), color="ink", width=0.8)
