"""S3, Chapter 5, fig:mt-game. Four in a row: a board of 4 rows of 4 products, each a product of two numbers from 3 to 9. Lan's counters (full) are on 12, 30 and 56; Ben's counters (rings) are on 27, 35 and 42. Nobody has four in a row yet.

Method: squares() of the kit for the board, a number in each square, and counter() of the school kit on the squares that are taken. The code checks that each number is a product of two numbers from 3 to 9, that the numbers differ, and that no player has a full row, column or diagonal.
"""
from mhb.figlib import figure
from mhb.figlib.school import counter, kid

from s3kit import check, squares

BOARD = ((24, 12, 45, 32), (35, 54, 21, 28), (18, 30, 56, 15), (42, 27, 36, 48))
LAN = {12, 30, 56}
BEN = {27, 35, 42}
U = 0.75


def wins(taken):
    lines = [[(i, j) for j in range(4)] for i in range(4)] + [[(i, j) for i in range(4)] for j in range(4)]
    lines += [[(k, k) for k in range(4)], [(k, 3 - k) for k in range(4)]]
    return any(all(BOARD[i][j] in taken for i, j in line) for line in lines)


ALT = ("A board of 4 rows of 4 squares. Top row: 24, a dark counter, 45, 32. Second row: a white counter, 54, 21, "
       "28. Third row: 18, two dark counters, 15. Bottom row: two white counters, 36, 48. The counters hide the "
       "numbers under them.")


@figure("s3-mt-game", size=(2.6, 2.6), alt=ALT)
def game(c):
    kid(c)
    products = {a * b for a in range(3, 10) for b in range(3, 10)}
    flat = [v for row in BOARD for v in row]
    check("all products", all(v in products for v in flat), True)
    check("all different", len(set(flat)), 16)
    check("no winner", wins(LAN) or wins(BEN), False)
    squares(c, 4, 4, u=U, fill="white")
    for i, row in enumerate(BOARD):
        for j, v in enumerate(row):
            x, y = j * U + U / 2, -i * U - U / 2
            if v in LAN or v in BEN:
                counter(c, (x, y), 0.3, "full" if v in LAN else "ring")
            else:
                c.text((x, y), str(v))
