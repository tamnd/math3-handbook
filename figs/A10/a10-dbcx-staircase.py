"""A10, Chapter 9, fig:dbcx-staircase. The differential d_2 of the first sequence as a staircase.

The program walks along the staircase and checks that d_2 has the bidegree (2, -1).
"""

from mhb.figlib import FULL, figure

START = (0, 1)
Y = (START[0] + 1, START[1] - 1)
MEET = (START[0] + 1, START[1])
END = (Y[0] + 1, Y[1])
assert MEET == (Y[0], Y[1] + 1)                           # d_I x_0 and d_II y are at the same place
assert (END[0] - START[0], END[1] - START[1]) == (2, -1)

ALT = ("A grid with three columns and two rows. An arrow d_I goes from x_0 at the upper left to the place in the "
       "middle of the upper row. An arrow d_II comes up to the same place from y below it. An arrow d_I goes from y "
       "to the right to d_I y. A dashed colored arrow d_2 joins x_0 with d_I y.")
DX, DY = 3.8, 2.0


def pos(x):
    return (x[0] * DX, x[1] * DY)


@figure("a10-dbcx-staircase", size=(0.9 * FULL, 2.35), alt=ALT)
def staircase(c):
    for i in range(4):
        c.segment(((i - 0.5) * DX, -0.5 * DY), ((i - 0.5) * DX, 1.5 * DY), color="light", width=0.6)
    for j in range(3):
        c.segment((-0.5 * DX, (j - 0.5) * DY), (2.5 * DX, (j - 0.5) * DY), color="light", width=0.6)
    for i, t in enumerate(("p", "p + 1", "p + 2")):
        c.label((i * DX, -0.55 * DY), t, pos="below", size="small", color="muted")
    for j, t in enumerate(("q - 1", "q")):
        c.label((-0.52 * DX, j * DY), t, pos="left", size="small", color="muted")
    x0, meet, y, end = map(pos, (START, MEET, Y, END))
    c.arrow((x0[0] + 0.35, x0[1]), (meet[0] - 0.75, meet[1]), label="d_I", pos="above", at=0.5)
    c.arrow((y[0], y[1] + 0.3), (meet[0], meet[1] - 0.35), label=r"d_{II}", pos="right", at=0.5)
    c.arrow((y[0] + 0.3, y[1]), (end[0] - 0.55, end[1]), label="d_I", pos="above", at=0.5)
    c.path([(x0[0] + 0.1, x0[1] - 0.35), (x0[0] + 0.7, -0.42 * DY), (end[0] - 0.5, -0.42 * DY),
            (end[0] - 0.12, end[1] - 0.3)], color="accent", width=1.1, dash="dashed", arrow="->")
    c.label((y[0] - 1.2, -0.4 * DY), "d_2", pos="above", color="accent")
    c.label(x0, "x_0", pos="center")
    c.label(meet, r"d_Ix_0 = d_{II}y", pos="above", gap=5)
    c.point(meet, r=1.6)
    c.label(y, "y", pos="center")
    c.label(end, "d_Iy", pos="center")
