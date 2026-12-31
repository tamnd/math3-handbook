"""D15, Chapter 6, fig:skch-count-min. The Count-Min table of ex:skch-count-min for the stream of Section 6.1, with
2 rows, 3 columns and the functions h_1(x) = ((2x + 1) mod 7) mod 3 and h_2(x) = ((3x + 2) mod 7) mod 3, where
the letters a, ..., e are the items 1, ..., 5.

The program fills the table and checks the counters [[12, 2, 6], [4, 7, 9]], the estimates 9, 6, 7, 4, 2, and
that the two cells of c hold 12 and 7.
"""

from mhb.figlib import figure, style, tint

LET = "abcde"
F = [9, 4, 3, 2, 2]
H = [lambda x: (2 * x + 1) % 7 % 3, lambda x: (3 * x + 2) % 7 % 3]
TABLE = [[0, 0, 0], [0, 0, 0]]
CELL = [[[], [], []], [[], [], []]]
for r in range(2):
    for i in range(5):
        TABLE[r][H[r](i + 1)] += F[i]
        CELL[r][H[r](i + 1)].append(LET[i])
assert TABLE == [[12, 2, 6], [4, 7, 9]]
EST = [min(TABLE[r][H[r](i + 1)] for r in range(2)) for i in range(5)]
assert EST == [9, 6, 7, 4, 2]
C_CELLS = [(r, H[r](3)) for r in range(2)]
assert C_CELLS == [(0, 0), (1, 1)] and [TABLE[r][k] for r, k in C_CELLS] == [12, 7]

ALT = ("A table of 2 rows and 3 columns, the columns numbered 0, 1, 2 above and the rows named row 1 and row 2 on "
       "the left. Row 1 holds 12 with the letters a and c, 2 with e, and 6 with b and d. Row 2 holds 4 with d "
       "and e, 7 with b and c, and 9 with a. The cell 12 of row 1 and the cell 7 of row 2, the cells of the "
       "letter c, are shaded and have thick borders.")


@figure("d15-skch-count-min", size=(3.4, 1.7), aspect="equal", alt=ALT)
def draw(c):
    w, h = 2.0, 1.3
    for r in range(2):
        y = (1 - r) * h
        for k in range(3):
            x = k * w
            box = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
            mark = (r, k) in C_CELLS
            c.polygon(box, fill=tint("series1", 0.7) if mark else None, color="ink",
                      width=style.CURVE if mark else style.AXIS)
            c.label((x + w / 2, y + 0.82), str(TABLE[r][k]), pos="center", size="")
            letters = r",\,".join(r"\mathtt{" + ch + "}" for ch in CELL[r][k])
            c.label((x + w / 2, y + 0.34), letters, pos="center", size="scriptsize")
        c.text((0, y + h / 2), f"row {r + 1}", pos="left", size="footnotesize", gap=3)
    for k in range(3):
        c.label((k * w + w / 2, 2 * h), str(k), pos="above", size="footnotesize", gap=2)
