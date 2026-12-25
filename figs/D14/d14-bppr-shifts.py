"""D14, Chapter 5, fig:bppr-shifts. Shifts of a large set and of a small set of words of length 4.

The words are the cells of a square: the first two digits give the row and the last two the column. The program makes the
shifts, that is, it adds a fixed word digit by digit modulo 2, and counts the cells that are covered.
"""

from mhb.figlib import FULL, figure, tint

ALL = set(range(16))
LARGE, U = ALL - {0b0101, 0b1011}, 0b0110
SMALL, US = {0b0000, 0b0110}, (0b0001, 0b0100, 0b1000, 0b1101)


def shift(s, u):
    return {r ^ u for r in s}


assert len(LARGE) == 14 and shift(LARGE, U) == ALL - {0b0011, 0b1101} and LARGE | shift(LARGE, U) == ALL
COVER = {r: i for i, u in enumerate(US, 1) for r in shift(SMALL, u)}
assert len(COVER) == 8 == len(US) * len(SMALL)

ALT = ("Four squares with four by four cells. In the first, a set S, all cells but two are shaded. In the "
       "second, the shift of S, two other cells are empty. In the third, a small set S, only two cells are "
       "shaded. In the fourth, the four shifts of the small set, eight cells are shaded, two with each of the "
       "numbers 1 to 4, and eight are empty.")


@figure("d14-bppr-shifts", size=(FULL, 1.55), alt=ALT)
def shifts(c):
    side = 0.5
    squares = [(LARGE, "S", {}), (shift(LARGE, U), r"S \oplus u", {}), (SMALL, "S", {}),
               (set(COVER), r"S \oplus u_1, \dots, S \oplus u_4", COVER)]
    for k, (cells, name, words) in enumerate(squares):
        x0 = k * 2.85 + 0.55 * (k > 1)
        for r in range(16):
            row, col = r >> 2, r & 3
            x, y = x0 + side * col, -side * row
            c.polygon([(x, y), (x + side, y), (x + side, y - side), (x, y - side)], width=0.5,
                      fill=tint("accent", 0.55) if r in cells else "white")
            if r in words:
                c.label((x + side / 2, y - side / 2), str(words[r]), pos="center", size="footnotesize")
        for i in range(4):
            c.label((x0, -side * (i + 0.5)), f"{i:02b}", pos="left", size="scriptsize", gap=2)
            c.label((x0 + side * (i + 0.5), 0), f"{i:02b}", pos="above", size="scriptsize", gap=1.5)
        c.label((x0 + 2 * side, -4 * side), name, pos="below", size="footnotesize", gap=4)
