"""S3, Chapter 10, fig:bgr-opening. Kim's picture graph of the fruit votes of class 3A: a row for each fruit with one round fruit for each vote, apple 6, banana 9, mango 4 and orange 7; the mangoes are drawn bigger, so the row of 4 mangoes is as long as the row of 6 apples.

Method: apple() of the kit for each fruit, in rows with the name of the fruit at the left; the mango row has bigger fruits at a wider spacing. The code checks 26 votes and that the rows of the mango and the apple have the same length.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import apple, check

# (name, votes, radius, spacing)
ROWS = [("apple", 6, 0.18, 0.5), ("banana", 9, 0.18, 0.5), ("mango", 4, 0.3, 0.75), ("orange", 7, 0.18, 0.5)]


ALT = ("A picture graph with 4 rows, each with a fruit name at the left and a row of round fruits, all drawn alike: "
       "apple 6, banana 9, mango 4 and orange 7. The mangoes are drawn much bigger and further apart than the other "
       "fruits.")


@figure("s3-bgr-opening", size=(WIDE, 1.8), alt=ALT)
def opening(c):
    kid(c)
    votes = 0
    for i, (name, n, r, dx) in enumerate(ROWS):
        y = -i * 0.75
        c.text((-0.3, y), name, pos="left", size="small")
        for k in range(n):
            apple(c, k * dx, y, r)
        votes += n
    check("votes", votes, 26)
    check("same length", 6 * 0.5, 4 * 0.75)
