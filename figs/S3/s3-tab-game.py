"""S3, Chapter 3, fig:tab-game. Table bingo: (a) the dice show 3 (the steps) and 5 (which means the table of 10), so the product is 3 x 10 = 30; (b) Lan's card of 3 rows of 3 numbers from the tables of 2, 5 and 10, with 30 crossed out.

Method: die() of the school kit; the card is squares() of the kit in white with a number in each square, and a cross of two segments on 30. The code checks that every number on the card is in one of the three tables, from 1 to 10.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import die, kid

from s3kit import check, squares

CARD = ((4, 15, 30), (18, 45, 70), (12, 25, 100))
U = 0.8


ALT = ("(a) the roll: a die with 3 dots, with steps under it, and a die with 5 dots, with table of 10 under it; "
       "below them, 3 times 10 equals 30. (b) Lan's card: 3 rows of 3 numbers, 4, 15, 30; 18, 45, 70; 12, 25, 100; "
       "the 30 is crossed out.")


@figure("s3-tab-game", size=(FULL, 1.9), panels=2, ratios=(1, 1.1), alt=ALT)
def game(a, b):
    kid(a)
    kid(b)
    die(a, 3, at=(0.0, 0.0), size=1.0)
    die(a, 5, at=(1.4, 0.0), size=1.0)
    a.text((0.0, -0.85), "steps")
    a.text((1.4, -0.85), "table of 10")
    a.label((0.7, -1.5), r"3 \times 10 = 30")
    a.caption = "the roll"
    squares(b, 3, 3, u=U, fill="white")
    tables = {k * t for k in range(1, 11) for t in (2, 5, 10)}
    for i, row in enumerate(CARD):
        for j, v in enumerate(row):
            x, y = j * U + U / 2, -i * U - U / 2
            b.text((x, y), str(v))
            check(f"{v} in a table", v in tables, True)
            if v == 30:
                for s in (-1, 1):
                    b.segment((x - 0.3, y - s * 0.3), (x + 0.3, y + s * 0.3), color="accent", width=1.6)
    b.caption = "Lan's card"
