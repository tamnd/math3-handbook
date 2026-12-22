"""S3, Chapter 6, fig:shr-game. Hide a corner: (a) a triangle of 4, 8 and 32 with the product 32 covered by a thumb; (b) a triangle of 6, 7 and 42 with the factor 7 covered.

Method: fact_triangle() of the kit with hide set to the covered corner. The code checks that each triangle is a true fact.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import check, fact_triangle

CARDS = ((32, 4, 8, "top"), (42, 6, 7, "right"))


ALT = ("Two triangles. (a) 4 and 8 at the bottom corners; the top corner is covered by a coloured thumb. (b) 42 at "
       "the top and 6 at the bottom left; the bottom right corner is covered by a thumb.")


@figure("s3-shr-game", size=(FULL, 1.5), panels=2, alt=ALT)
def game(a, b):
    for p, (top, left, right, hide) in zip((a, b), CARDS):
        kid(p)
        fact_triangle(p, top, left, right, hide=hide)
        check(f"{left} x {right}", left * right, top)
