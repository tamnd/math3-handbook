"""S3, Chapter 7, fig:rem-cars. 14 children in cars of 4: three full cars with 4 children each, and a fourth car with 2 children and 2 empty seats.

Method: a car is a body (a rounded rectangle) with a roof, two wheels, and 4 windows; a child is a round head in a window, and an empty seat is an empty window. The code checks 14 children and 4 cars.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import FILL, LINE, THIN, check

SEATS = 4
CHILDREN = 14


def car(c, x, kids):
    c.rounded_rect(x, 0.0, x + 2.0, 0.55, 0.12, color="ink", width=LINE, fill="white")
    c.polygon([(x + 0.1, 0.55), (x + 0.3, 1.05), (x + 1.7, 1.05), (x + 1.9, 0.55)], color="ink", width=LINE,
              fill="white")
    for s in (0.45, 1.55):
        c.circle((x + s, 0.0), 0.17, color="ink", width=LINE, fill="ink")
    for k in range(SEATS):
        wx = x + 1.0 + (k - 1.5) * 0.34
        c.rounded_rect(wx - 0.14, 0.63, wx + 0.14, 0.96, 0.05, color="ink", width=THIN, fill="white")
        if k < kids:
            c.circle((wx, 0.79), 0.1, color="ink", width=THIN, fill=FILL)
    return kids


ALT = ("4 cars in a row, each with 4 windows. In the first 3 cars a child's head shows in every window. In the "
       "fourth car the first 2 windows have a head and the last 2 are empty.")


@figure("s3-rem-cars", size=(FULL, 0.9), alt=ALT)
def cars(c):
    kid(c)
    loads = [SEATS] * (CHILDREN // SEATS) + [CHILDREN % SEATS]
    n = sum(car(c, k * 2.3, kids) for k, kids in enumerate(loads))
    check("children", n, CHILDREN)
    check("cars", len(loads), 4)
