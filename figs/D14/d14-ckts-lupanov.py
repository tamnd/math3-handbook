"""D14, Chapter 6, fig:ckts-lupanov. The table of a function of four variables, cut into strips of two rows."""

from mhb.figlib import WIDE, figure, tint

TABLE = [[int(r + v in (2, 3, 5)) for v in range(4)] for r in range(4)]
assert ["".join(map(str, row)) for row in TABLE] == ["0011", "0110", "1101", "1010"]
LOWER = [(TABLE[2][v], TABLE[3][v]) for v in range(4)]
SAME = [v for v in range(4) if LOWER[v] == (1, 0)]
assert SAME == [1, 3]

ALT = ("A table with four rows and four columns of zeros and ones. The rows are named by x 1 x 2 equal to 00, 01, 10, "
       "11 and read 0011, 0110, 1101, 1010. The columns are named by x 3 x 4 equal to 00, 01, 10, 11. A gap divides "
       "the table into an upper and a lower strip of two rows each. In the lower strip the columns 01 and 11 are "
       "colored. Both contain 1 above 0. The words upper strip and lower strip stand at the right.")


@figure("d14-ckts-lupanov", size=(WIDE, 2.9), alt=ALT)
def lupanov(c):
    gap = 0.3

    def cell(r, v):
        return v * 0.8, -0.6 * r - (gap if r >= 2 else 0)

    for v in SAME:
        (x, y), (_, z) = cell(2, v), cell(3, v)
        c.polygon([(x, y), (x + 0.8, y), (x + 0.8, z - 0.6), (x, z - 0.6)], color=None, fill=tint("accent", 0.7))
    for r in range(4):
        for v in range(4):
            x, y = cell(r, v)
            c.polygon([(x, y), (x + 0.8, y), (x + 0.8, y - 0.6), (x, y - 0.6)], width=0.6)
            c.label((x + 0.4, y - 0.3), str(TABLE[r][v]), pos="center")
        c.label((-0.1, cell(r, 0)[1] - 0.3), f"{r:02b}", pos="left", size="footnotesize")
        c.label((cell(0, r)[0] + 0.4, 0.05), f"{r:02b}", pos="above", size="footnotesize")
    c.label((-0.75, -1.35), "x_1 x_2", pos="left")
    c.label((1.6, 0.4), "x_3 x_4", pos="above")
    c.text((3.4, -0.6), "upper strip", pos="right", size="footnotesize", color="muted")
    c.text((3.4, -0.6 * 3 - gap), "lower strip", pos="right", size="footnotesize", color="muted")
    c.view(-1.9, 5.1, -2.8, 0.85)
