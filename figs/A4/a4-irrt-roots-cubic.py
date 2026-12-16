"""A4, Chapter 6, fig:irrt-roots-cubic. The values of three cubics over F_5 at the five elements of F_5.

A cubic over a field is irreducible exactly when it has no root, so a table of five values decides each one. The
program computes the values of x^3 + x + 1, x^3 + 2x + 1 and x^3 + x + 2 modulo 5, and checks that only the last one
has a zero, at x = 4.
"""

from mhb.figlib import FULL, figure, tint

P = 5
CUBICS = [(r"x^3 + x + 1", (1, 1, 0, 1)), (r"x^3 + 2x + 1", (1, 2, 0, 1)), (r"x^3 + x + 2", (2, 1, 0, 1))]
VALUES = [[sum(c * x ** i for i, c in enumerate(f)) % P for x in range(P)] for _, f in CUBICS]
assert VALUES[0] == [1, 3, 1, 1, 4] and VALUES[1] == [1, 4, 3, 4, 3] and VALUES[2] == [2, 4, 2, 2, 0]
assert [0 in v for v in VALUES] == [False, False, True]

ALT = ("Three column charts, one for each cubic over F_5, with the points 0 to 4 on the horizontal axis and the "
       "values 0 to 4 on the vertical axis. Left, x^3 + x + 1: values 1, 3, 1, 1, 4. Middle, x^3 + 2x + 1: values "
       "1, 4, 3, 4, 3. Right, x^3 + x + 2: values 2, 4, 2, 2, 0, with the zero at x = 4 marked by a ring.")

W = 0.6


def chart(c, name, vals):
    c.axes(-0.5, 4.5, 0, 4.3, xlabel="", ylabel="", xticks=range(5), yticks=range(5), grid=True, origin=(-0.5, 0),
           zero="", over=0.25)
    for x, v in enumerate(vals):
        if v:
            c.polygon([(x - W / 2, 0), (x + W / 2, 0), (x + W / 2, v), (x - W / 2, v)], fill=tint("accent", 0.6),
                      color="accent", width=0.6)
        else:
            c.point((x, 0), color="accent", hollow=True, r=3.2)
    c.label((2, 4.9), name, pos="center", size="footnotesize")


@figure("a4-irrt-roots-cubic", size=(FULL, 1.9), panels=3, alt=ALT)
def roots(a, b, c):
    for canvas, (name, _), vals in zip((a, b, c), CUBICS, VALUES):
        chart(canvas, name, vals)
