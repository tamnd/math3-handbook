"""F5, Chapter 4, fig:murec-gandy. One step of the cellular automaton rule 110.

Above, the rule as a table: the eight neighborhoods l c r from 111 down to 000, each with the new value of the middle
cell, rule(l, c, r) = bit 4l + 2c + r of 110. The bits read 0, 1, 1, 0, 1, 1, 1, 0, which is 110 in binary. Below, a
row of 16 cells and the row after one step, each cell computed at once from the three cells above it, with 0 beyond
the ends. The program checks the table, the step of the check chk:murec-church-turing (0001000 goes to 0011000), and
the two cases the check quotes (110 gives 1, 100 gives 0).
"""

from mhb.figlib import FULL, figure, tint

RULE = 110


def rule(l, c, r):
    return (RULE >> (4 * l + 2 * c + r)) & 1


def step(row):
    p = [0, *row, 0]
    return [rule(p[i - 1], p[i], p[i + 1]) for i in range(1, len(p) - 1)]


NBHD = [(v >> 2 & 1, v >> 1 & 1, v & 1) for v in range(7, -1, -1)]
BITS = [rule(*n) for n in NBHD]
assert BITS == [0, 1, 1, 0, 1, 1, 1, 0] and int("".join(map(str, BITS)), 2) == 110
assert rule(1, 1, 0) == 1 and rule(1, 0, 0) == 0
assert step([0, 0, 0, 1, 0, 0, 0]) == [0, 0, 1, 1, 0, 0, 0]
ROW = [0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0]
NEXT = step(ROW)
assert len(ROW) == 16
assert NEXT == [0, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 0, 0]

ALT = ("Above, a table of eight columns, the neighborhoods 111, 110, 101, 100, 011, 010, 001 and 000, each drawn as "
       "three small cells, with the new middle value below: 0, 1, 1, 0, 1, 1, 1, 0. Below, a row of 16 cells, "
       "0001001101111100, and under it the row after one step, 0011011111000100. Thin lines from three cells of the "
       "upper row meet at one cell of the lower row, to show that each new cell depends on its three cells above.")


def cells(c, x0, y, bits, w, color="ink"):
    for i, b in enumerate(bits):
        x = x0 + i * w
        c.path([(x, y), (x + w, y), (x + w, y + w), (x, y + w)], closed=True, color="muted", width=0.4,
               fill=tint(color, 0.35) if b else "white")


@figure("f5-murec-gandy", size=(FULL, 2.3), alt=ALT)
def gandy(c):
    c.view(-0.6, 6.0, -1.55, 1.15)
    s = 0.15
    for k, (n, b) in enumerate(zip(NBHD, BITS)):
        x = k * 0.7
        cells(c, x, 0.75, n, s)
        cells(c, x + s, 0.75 - s - 0.06, [b], s, color="accent")
        c.label((x + 1.5 * s, 0.75 + s), "".join(map(str, n)), pos="above", size="tiny", color="muted")
        c.label((x + 1.5 * s, 0.75 - s - 0.06), str(b), pos="below", size="tiny", color="accent")
    c.text((5.6, 0.75), "rule 110", pos="right", size="scriptsize", color="muted")
    w = 0.3
    y1, y2 = -0.55, -1.25
    cells(c, 0.0, y1, ROW, w)
    cells(c, 0.0, y2, NEXT, w, color="accent")
    c.text((-0.08, y1 + w / 2), "row", pos="left", size="scriptsize")
    c.text((-0.08, y2 + w / 2), "next", pos="left", size="scriptsize", color="accent")
    j = 5                                   # the cell whose three parents are drawn
    for d in (-1, 0, 1):
        c.path([((j + d + 0.5) * w, y1), ((j + 0.5) * w, y2 + w)], width=0.4, color="accent")
