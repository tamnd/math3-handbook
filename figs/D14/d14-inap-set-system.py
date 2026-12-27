"""D14, Chapter 12, fig:inap-set-system. An opposite pair covers the eight points, three other sets do not."""

from itertools import product

from mhb.figlib import FULL, figure, tint

POINTS = list(product((0, 1), repeat=3))
LEFT = [("C_1", lambda x: x[0] == 1), (r"B \setminus C_1", lambda x: x[0] == 0)]
RIGHT = [("C_1", lambda x: x[0] == 1), (r"B \setminus C_2", lambda x: x[1] == 0), ("C_3", lambda x: x[2] == 1)]
assert all(any(f(x) for _, f in LEFT) for x in POINTS)
MISSED = [x for x in POINTS if not any(f(x) for _, f in RIGHT)]
assert MISSED == [(0, 1, 0)]

ALT = ("Two tables with eight columns for the points 000 to 111. A cell is coloured if the set of the row contains "
       "the point. Left: the row C1 has its last four cells coloured and the row of its complement the first four, "
       "so each column has a coloured cell. Right: the row C1 has the last four cells coloured, the row of the "
       "complement of C2 the cells 000, 001, 100 and 101, and the row C3 the cells 001, 011, 101 and 111. The column "
       "010 has no coloured cell. It has a heavy frame.")

W, H = 0.56, 0.5


def table(c, x0, rows):
    top = 0.0
    for j, x in enumerate(POINTS):
        c.label((x0 + W * (j + 0.5), top + 0.2), "".join(map(str, x)), pos="center", size="scriptsize",
                color="accent" if rows is RIGHT and x in MISSED else "ink")
    for i, (name, f) in enumerate(rows):
        y = top - H * (i + 1)
        for j, x in enumerate(POINTS):
            c.polygon([(x0 + W * j, y), (x0 + W * (j + 1), y), (x0 + W * (j + 1), y + H), (x0 + W * j, y + H)],
                      width=0.5, color="muted", fill=tint("accent", 0.5) if f(x) else "white")
        c.label((x0, y + H / 2), name, pos="left", size="footnotesize", gap=3)


@figure("d14-inap-set-system", size=(FULL, 1.1), alt=ALT)
def set_system(c):
    second = 7.4
    table(c, 0, LEFT)
    table(c, second, RIGHT)
    j = POINTS.index(MISSED[0])
    c.polygon([(second + W * j, -3 * H), (second + W * (j + 1), -3 * H), (second + W * (j + 1), 0),
               (second + W * j, 0)], width=1.8, color="accent")
