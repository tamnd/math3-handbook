"""P5, Chapter 12, fig:mbch-errors. The three kinds of wrong pairs of messages, for 8 and 8 messages.

The program counts the cells: 7 with a wrong m1 only, 7 with a wrong m2 only, 49 with both wrong.
"""

from mhb.figlib import WIDE, figure, tint

N, TRUE = 8, (2, 5)
CELLS = [(i, j) for i in range(N) for j in range(N)]
ROW = [p for p in CELLS if p[1] == TRUE[1] and p[0] != TRUE[0]]
COLUMN = [p for p in CELLS if p[0] == TRUE[0] and p[1] != TRUE[1]]
assert (len(ROW), len(COLUMN), len(CELLS) - 1 - len(ROW) - len(COLUMN)) == (7, 7, 49)

ALT = ("A square of 8 by 8 cells, with the message m1 along the lower side and the message m2 along the left side. One "
       "cell is black, the true pair. The 7 other cells of its row are shaded in the accent colour, with the words only m1 "
       "wrong. The 7 other cells of its column are grey, with the words only m2 wrong. The 49 other cells are white, with "
       "the words both wrong.")


def cell(c, p, fill):
    x, y = p
    c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=fill, color=None)


@figure("p5-mbch-errors", size=(WIDE, 2.8), alt=ALT)
def errors(c):
    for p in ROW:
        cell(c, p, tint("accent", 0.6))
    for p in COLUMN:
        cell(c, p, tint("muted", 0.6))
    cell(c, TRUE, "ink")
    for k in range(N + 1):
        c.segment((0, k), (N, k), color="muted", width=0.5)
        c.segment((k, 0), (k, N), color="muted", width=0.5)
    c.label((4, 0), "m_1", pos="below", gap=5)
    c.label((0, 4), "m_2", pos="left", gap=5)
    c.text((8, TRUE[1] + 0.5), "only $m_1$ wrong", pos="right", size="footnotesize", gap=6)
    c.text((TRUE[0] + 0.5, 8), "only $m_2$ wrong", pos="above", size="footnotesize", gap=4)
    c.text((8, 2.0), "both wrong", pos="right", size="footnotesize", gap=6)
