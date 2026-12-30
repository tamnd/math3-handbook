"""A14, Chapter 5, fig:ogh-hahn. A schematic picture of Hahn's embedding: two rows of real coefficients, one cell
for each of four Archimedean classes, with the classes of larger elements on the left. Row g = (0, 2.5, -1, 0.3) is
positive and row h = (0, 0, -4, 7) is negative; the first nonzero coefficient of each row is in color. Checked by the
asserts: the sign of each row is the sign of its first nonzero entry."""

from mhb.figlib import figure

ROWS = {"g": [0, 2.5, -1, 0.3], "h": [0, 0, -4, 7]}


def sign(row):
    return next((1 if v > 0 else -1) for v in row if v != 0)


assert sign(ROWS["g"]) == 1 and sign(ROWS["h"]) == -1

ALT = ("A table with four columns labelled gamma 1 to gamma 4 and an arrow above pointing left, labelled larger "
       "elements. Row g holds 0, 2.5, -1, 0.3 with 2.5 in color and the note g > 0. Row h holds 0, 0, -4, 7 with -4 "
       "in color and the note h < 0.")


@figure("a14-ogh-hahn", size=(4.4, 1.6), alt=ALT)
def hahn(c):
    w, hgt = 0.9, 0.45
    for j in range(4):
        c.label((j * w + w / 2, 2 * hgt + 0.12), rf"\gamma_{j + 1}", pos="above", size="scriptsize")
    c.arrow((4 * w, 2 * hgt + 0.65), (0, 2 * hgt + 0.65), width=0.5)
    c.text((2 * w, 2 * hgt + 0.65), "larger elements", pos="above", size="scriptsize")
    for i, (name, row) in enumerate(ROWS.items()):
        y0 = (1 - i) * hgt
        c.label((-0.05, y0 + hgt / 2), name, pos="left", size="scriptsize")
        first = next(j for j, v in enumerate(row) if v != 0)
        for j, v in enumerate(row):
            c.polygon([(j * w, y0), ((j + 1) * w, y0), ((j + 1) * w, y0 + hgt), (j * w, y0 + hgt)], color="ink",
                      width=0.4)
            c.label((j * w + w / 2, y0 + hgt / 2), f"{v:g}", pos="center", size="scriptsize",
                    color="accent" if j == first else "ink")
        c.label((4 * w + 0.1, y0 + hgt / 2), f"{name} > 0" if sign(row) > 0 else f"{name} < 0", pos="right",
                size="scriptsize")
