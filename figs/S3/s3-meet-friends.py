"""S3, front matter (How to use this book), fig:s3-friends. Lan, Ben and Kim, the three friends of the book.

Method: child() of the kit draws each friend as in S1 and S2, side by side at equal steps, with the name under each: Lan with two buns, Ben with a cap and Kim with a bow.
"""
from mhb.figlib import HALF, figure
from mhb.figlib.school import kid

from s3kit import child


ALT = ("Three smiling children side by side with their names under them: Lan, with two buns in her hair; Ben, in a "
       "cap; and Kim, with a bow on her head.")


@figure("s3-meet-friends", size=(HALF + 0.4, 1.3), alt=ALT)
def meet(c):
    kid(c)
    for k, name in enumerate(("Lan", "Ben", "Kim")):
        child(c, k * 1.6, 0.0, name, s=1.4)
