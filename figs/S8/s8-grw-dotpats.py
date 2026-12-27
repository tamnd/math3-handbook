"""S8, Chapter 2, fig:grw-dots, fig:grw-squares and fig:grw-triangles.

fig:grw-dots: Kim's corners of dots, steps 1 to 4 (3, 5, 7, 9 dots), the corner dot in the accent.
fig:grw-squares: the square numbers 1, 4, 9, 16 as n by n dots; the dots that each step adds are white with a ring,
and the gaps +3, +5, +7 are written between the steps.
fig:grw-triangles: (a) the triangle numbers 1, 3, 6, 10 as staircases of dots, the new bottom row ringed; (b) two
staircases of 4 rows fill a rectangle of 5 by 4 dots, so 2 x 10 = 20.

Method: the kit draws the dots and gives back their counts; the code checks them against n + n + 1, n x n and
n (n + 1) / 2.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s8kit_grw import check, corner, square_dots, triangle_dots

G = 0.3


ALT_GRW_DOTS = ("Four L shapes of dots, labelled step 1 to step 4. Each has a purple corner dot at the bottom left, "
                "a black arm going up and a black arm going right. The arms are 1, 2, 3 and 4 dots long, so the "
                "steps have 3, 5, 7 and 9 dots.")


@figure("s8-grw-dots", size=(FULL, 1.9), alt=ALT_GRW_DOTS)
def dots(c):
    kid(c)
    x = 0.0
    for n in (1, 2, 3, 4):
        got = corner(c, n, at=(x, 0), g=G)
        check(f"dots of step {n}", got, 2 * n + 1)
        c.text((x + n * G / 2, -0.25), f"step {n}", pos="below", size="normalsize")
        x += n * G + 0.95


ALT_GRW_SQUARES = ("Four squares of dots, labelled 1 times 1 = 1, 2 times 2 = 4, 3 times 3 = 9 and 4 times 4 = 16. "
                   "In each, the dots of the square before are black, and a new row on top and a new column on the "
                   "right are white. Between the squares are +3, +5 and +7.")


@figure("s8-grw-squares", size=(FULL, 2.0), alt=ALT_GRW_SQUARES)
def squares(c):
    kid(c)
    x = 0.0
    prev = None
    for n in (1, 2, 3, 4):
        got = square_dots(c, n, at=(x, 0), g=G, new=n > 1)
        check(f"square number {n}", got, n * n)
        c.label((x + (n - 1) * G / 2, -0.25), rf"{n} \times {n} = {n * n}", pos="below", size="normalsize")
        if prev is not None:
            check(f"gap after {n - 1}", n * n - prev, 2 * (n - 1) + 1)
            c.label((x - 0.5, (n - 1) * G / 2), f"+{n * n - prev}", pos="center", size="normalsize", color="accent")
        prev = n * n
        x += (n - 1) * G + 1.0


ALT_GRW_TRIANGLES = ("(a) Staircases of dots labelled 1, 3, 6 and 10, with 1, 2, 3 and 4 rows; the bottom row of the "
                     "last three is white, the other dots are black. (b) A rectangle of 4 rows of 5 dots, with "
                     "braces 5 and 4: a black staircase of 1, 2, 3, 4 dots at the left and a white one fills the "
                     "rest. Label: 5 times 4 = 20, and 20 divided by 2 = 10.")


@figure("s8-grw-triangles", size=(FULL, 2.0), panels=2, ratios=(1.7, 1), share=False, alt=ALT_GRW_TRIANGLES)
def triangles(a, b):
    kid(a)
    x = 0.0
    for n in (1, 2, 3, 4):
        got = triangle_dots(a, n, at=(x, 0), g=G, new=n > 1)
        check(f"triangle number {n}", got, n * (n + 1) // 2)
        a.label((x + (n - 1) * G / 2, -0.25), str(got), pos="below", size="normalsize")
        x += (n - 1) * G + 0.75
    a.caption = "the triangle numbers"

    kid(b)
    n = 4
    one = triangle_dots(b, n, at=(0, 0), g=G)
    two = triangle_dots(b, n, at=(0, 0), g=G, ring_all=True, flip=True)
    check("two staircases", one + two, n * (n + 1))
    b.brace((0, -0.2), (n * G, -0.2), "", amplitude=3)
    b.brace((n * G + 0.2, (n - 1) * G), (n * G + 0.2, 0), "", amplitude=3)
    b.label((n * G / 2, -0.4), str(n + 1), pos="below", size="normalsize")
    b.label((n * G + 0.4, (n - 1) * G / 2), str(n), pos="right", size="normalsize")
    b.caption = r"$5 \times 4 = 20$, and $20 \div 2 = 10$"
