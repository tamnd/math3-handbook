"""S3, Chapter 2, fig:arr-grid. Arrays of squares: (a) 2 rows of 5; (b) 4 rows of 3; (c) a bar of chocolate with 3 rows of 6 pieces.

Method: squares() of the kit with one square size in all panels; the chocolate bar is squares() in a dark fill with a small raised square in each piece. The code checks 10, 12 and 18.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s3kit import check, squares

U = 0.45
SHAPES = ((2, 5), (4, 3), (3, 6))


ALT = ("Three blocks of squares side by side. (a) A wide block, 2 rows of 5 squares. (b) A tall block, 4 rows of 3 "
       "squares. (c) A dark bar of chocolate, 3 rows of 6 pieces, with a small raised square in each piece.")


@figure("s3-arr-grid", size=(FULL, 1.7), panels=3, ratios=(5, 3, 6), alt=ALT)
def grid(*panels):
    for p, (r, k) in zip(panels, SHAPES):
        kid(p)
    a, b, c = panels
    w, h = squares(a, 2, 5, u=U)
    check("a", round(w / U) * round(h / U), 10)
    w, h = squares(b, 4, 3, u=U)
    check("b", round(w / U) * round(h / U), 12)
    w, h = squares(c, 3, 6, u=U, fill=tint("accent", 0.3))
    for i in range(3):
        for j in range(6):
            x, y = j * U + 0.1, -i * U - 0.1
            c.polygon([(x, y), (x + U - 0.2, y), (x + U - 0.2, y - U + 0.2), (x, y - U + 0.2)], color="ink",
                      width=0.3)
    check("c", round(w / U) * round(h / U), 18)
    c.caption = "chocolate"
