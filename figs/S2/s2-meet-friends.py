"""S2, front matter (How to use this book), fig:meet-friends. Lan, Ben and Kim, the three friends of the book.

Method: child() draws each friend as in S1, side by side at equal steps, with the name under each: Lan with two buns, Ben with a cap and Kim with a bow.
"""
from mhb.figlib import HALF, figure
from mhb.figlib.school import kid

from s2kit import child


ALT = ("Three children side by side with their names under them: Lan, with two buns, Ben, in a cap, and Kim, with a "
       "bow.")


@figure("s2-meet-friends", size=(HALF + 0.4, 1.3), alt=ALT)
def meet(c):
    kid(c)
    for k, name in enumerate(("Lan", "Ben", "Kim")):
        child(c, k * 1.6, 0.0, name, s=1.4)
