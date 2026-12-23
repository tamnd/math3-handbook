"""S3, Chapter 9, fig:csq-game. Fill the grid after four turns: a grid of 10 by 10 squares with Lan's rectangles of 3 by 4 and 2 by 5 in the darker fill and Ben's rectangles of 6 by 1 and 4 by 4 in the light fill, each with its area in a white tag; a key at the right names the fills.

Method: squares() of the kit for the empty grid, cells() of the kit for each rectangle on top, and a label on a white tag for each area. The code checks that no two rectangles share a square and that the areas are 12, 10, 6 and 16.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import FILL, LIGHT, THIN, cells, check, squares

U = 0.3
# (top row, left column, rows, columns, player)
TURNS = [(0, 0, 3, 4, "Lan"), (5, 0, 2, 5, "Lan"), (0, 9, 6, 1, "Ben"), (4, 5, 4, 4, "Ben")]
FILLS = {"Lan": FILL, "Ben": LIGHT}


ALT = ("A 10 by 10 grid with four rectangles, each with its area on a white tag; a key at the right shows dark for "
       "Lan and light for Ben. Dark: 3 rows of 4 at the top left, tag 12, and 2 rows of 5 lower on the left, tag "
       "10. Light: a column of 6 at the right edge, tag 6, and a 4 by 4 square near the middle, tag 16.")


@figure("s3-csq-game", size=(WIDE, 2.4), alt=ALT)
def game(c):
    kid(c, "normalsize")
    squares(c, 10, 10, u=U, fill="white")
    used = set()
    areas = []
    for r0, c0, rows, cols, who in TURNS:
        places = [(r0 + i, c0 + j) for i in range(rows) for j in range(cols)]
        check("free squares", used & set(places), set())
        used |= set(places)
        areas.append(cells(c, places, u=U, fill=FILLS[who]))
        x, y = (c0 + cols / 2) * U, -(r0 + rows / 2) * U
        c.rounded_rect(x - 0.15, y - 0.11, x + 0.15, y + 0.11, 0.04, color="ink", width=THIN, fill="white")
        c.label((x, y), str(rows * cols), pos="center")
    check("areas", areas, [12, 10, 6, 16])
    for k, who in enumerate(("Lan", "Ben")):
        y = -0.6 - k * 0.6
        cells(c, [(0, 0)], at=(3.4, y + 0.15), u=U, fill=FILLS[who])
        c.text((3.4 + U + 0.15, y), who, pos="right")
