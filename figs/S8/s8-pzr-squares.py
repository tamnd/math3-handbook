"""S8, Chapter 11, fig:pzr-opening, fig:pzr-square and fig:pzr-practice.

fig:pzr-opening: Kim's puzzle: an empty 3 by 3 square and the nine number cards 1 to 9.
fig:pzr-square: (a) the square 4 9 2 / 3 5 7 / 8 1 6, with the sum 15 at the end of each of its 8 lines; (b) the 4
lines through the middle: the two numbers at the ends of each line add up to 10.
fig:pzr-practice: (a) the square 8 ? 6 / ? 5 ? / ? ? 2 to complete with 1 to 9; (b) the square 9 ? 7 / ? 6 ? / ? ? 3 to
complete with 2 to 10.

Method: check() tests that each completed square uses its numbers once and that all 8 lines have the sum the text
quotes, so the blanks of the practice squares have the answers of the solutions.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s8kit_pzr import check, lines, square

LO = [4, 9, 2, 3, 5, 7, 8, 1, 6]
PA = [8, 1, 6, 3, 5, 7, 4, 9, 2]
PB = [9, 2, 7, 4, 6, 8, 5, 10, 3]


def good(nums, first, total):
    check("numbers", sorted(nums), list(range(first, first + 9)))
    check("sums", {sum(nums[i] for i in ln) for ln in lines()}, {total})


ALT_PZR_OPENING = ("On the left, an empty 3 by 3 square of 9 boxes. On the right, 9 number cards, 1 to 9, laid out "
                   "in three rows of three.")


@figure("s8-pzr-opening", size=(4.0, 1.6), alt=ALT_PZR_OPENING)
def opening(c):
    kid(c, "normalsize")
    square(c, [None] * 9, at=(0, 1.5), cell=0.5)
    for k in range(9):
        r, j = divmod(k, 3)
        x, y = 2.2 + j * 0.62, 1.4 - r * 0.55
        c.rounded_rect(x, y - 0.42, x + 0.45, y, 0.06, color="ink", width=0.6, fill=tint("series2", 0.6))
        c.label((x + 0.225, y - 0.21), str(k + 1), pos="center", size="normalsize")


ALT_PZR_SQUARE = ("(a) A 3 by 3 square with rows 4 9 2, 3 5 7 and 8 1 6, and arrows marked 15 out from every row, "
                  "column and diagonal, 8 in all. (b) The same square with 5 in grey in the middle and colour pairs "
                  "4 and 6, 9 and 1, 2 and 8, 3 and 7. A key shows each pair adding to 10.")


@figure("s8-pzr-square", size=(FULL, 1.9), panels=2, alt=ALT_PZR_SQUARE)
def solved(a, b):
    good(LO, 1, 15)
    kid(a, "normalsize")
    square(a, LO, at=(0, 0), cell=0.55, sums=True)
    a.caption = "each line adds up to 15"
    kid(b, "normalsize")
    pairs = ((0, 8), (1, 7), (2, 6), (3, 5))
    cols = ("series1", "series2", "series3", "series4")
    fill = {4: "light"}
    for (i, j), col in zip(pairs, cols):
        fill[i] = fill[j] = col
    square(b, LO, at=(0, 0), cell=0.55, filled=fill)
    for k, ((i, j), col) in enumerate(zip(pairs, cols)):
        check("pair", LO[i] + LO[j], 10)
        y = -0.25 - 0.38 * k
        b.rounded_rect(2.0, y - 0.13, 2.26, y + 0.13, 0.04, color="ink", width=0.5, fill=tint(col, 0.6))
        b.label((2.35, y), rf"{LO[i]} + {LO[j]} = 10", pos="right", size="footnotesize")
    b.caption = "the two ends of each line through the middle"


ALT_PZR_PRACTICE = ("Two 3 by 3 squares with some boxes empty. (a) Use 1 to 9: 8 top left, 6 top right, 5 in the "
                    "middle, 2 bottom right; the other 5 boxes are empty. (b) Use 2 to 10: 9 top left, 7 top right, "
                    "6 in the middle, 3 bottom right; the other 5 boxes are empty.")


@figure("s8-pzr-practice", size=(FULL, 1.6), panels=2, alt=ALT_PZR_PRACTICE)
def practice(a, b):
    good(PA, 1, 15)
    good(PB, 2, 18)
    show = (0, 2, 4, 8)
    kid(a, "normalsize")
    square(a, [v if i in show else None for i, v in enumerate(PA)], cell=0.5)
    a.caption = "use 1 to 9"
    kid(b, "normalsize")
    square(b, [v if i in show else None for i, v in enumerate(PB)], cell=0.5)
    b.caption = "use 2 to 10"
