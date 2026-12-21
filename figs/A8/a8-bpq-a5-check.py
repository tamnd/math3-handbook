"""A8, Chapter 7, fig:bpq-a5-check. The cells of the table of A_5 that the class lemma tests.

The program takes the table of A_5 in Q(sqrt 5) as in Chapter 4, with the class sizes 1, 15, 20, 12, 12, and checks
the row orthogonality relations. It lists the cells with gcd(|C|, chi(1)) = 1 and both above 1, checks that there
are five of them (degree 3 at size 20 twice, degree 4 at size 15, degree 5 at the two classes of size 12) and that
each holds 0, as the class lemma says.
"""

from fractions import Fraction as F
from math import gcd

from mhb.figlib import FULL, figure


class Q5:
    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)

    def __add__(self, o):
        return Q5(self.a + o.a, self.b + o.b)

    def __mul__(self, o):
        return Q5(self.a * o.a + 5 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b


PHI, PHI2 = Q5(F(1, 2), F(1, 2)), Q5(F(1, 2), F(-1, 2))
assert PHI * PHI == PHI + Q5(1)
SIZES = [1, 15, 20, 12, 12]
I = Q5
TABLE = [[I(1), I(1), I(1), I(1), I(1)], [I(3), I(-1), I(0), PHI, PHI2], [I(3), I(-1), I(0), PHI2, PHI],
         [I(4), I(0), I(1), I(-1), I(-1)], [I(5), I(1), I(-1), I(0), I(0)]]
for x in TABLE:
    for y in TABLE:
        s = Q5(0)
        for n, u, v in zip(SIZES, x, y):
            s = s + Q5(n) * u * v
        assert s == Q5(60 if x is y else 0)
DEG = [int(r[0].a) for r in TABLE]
MARK = [(i, j) for i in range(5) for j in range(5) if DEG[i] > 1 and SIZES[j] > 1 and gcd(DEG[i], SIZES[j]) == 1]
assert MARK == [(1, 2), (2, 2), (3, 1), (4, 3), (4, 4)]
assert all(TABLE[i][j] == Q5(0) for i, j in MARK)

ALT = ("The character table of A 5 with columns 1, (1 2)(3 4), (1 2 3), (1 2 3 4 5), (1 3 5 2 4) of sizes 1, 15, "
       "20, 12, 12, and rows 1, 1, 1, 1, 1; 3, minus 1, 0, phi, 1 minus phi; 3, minus 1, 0, 1 minus phi, phi; 4, 0, "
       "1, minus 1, minus 1; 5, 1, minus 1, 0, 0. Five cells are shaded and outlined: the two zeros of the degree 3 "
       "rows in the column of size 20, the zero of the degree 4 row in the column of size 15, and the two zeros of "
       "the degree 5 row in the columns of size 12.")

HEAD = ["1", r"(1\,2)(3\,4)", r"(1\,2\,3)", r"(1\,2\,3\,4\,5)", r"(1\,3\,5\,2\,4)"]
NAMES = [r"1", r"\chi_3", r"\chi_3'", r"\chi_4", r"\chi_5"]


def tex(v):
    if v == PHI:
        return r"\varphi"
    if v == PHI2:
        return r"1-\varphi"
    return str(v.a.numerator)


@figure("a8-bpq-a5-check", size=(FULL, 2.3), alt=ALT)
def a5check(c):
    x0, cw, rh, top = 0.0, 1.95, 0.46, 1.5
    xs = [x0 + 1.6 + cw * (j + 0.5) for j in range(5)]
    for x, h, s in zip(xs, HEAD, SIZES):
        c.label((x, top), h, pos="center", size="footnotesize")
        c.label((x, top - 0.38), r"|C| = " + str(s), pos="center", size="scriptsize", color="muted")
    line = top - 0.62
    c.segment((x0 + 0.1, line), (xs[-1] + cw / 2, line), color="muted", width=0.4)
    c.segment((x0 + 1.6, top + 0.25), (x0 + 1.6, line - rh * 5), color="muted", width=0.4)
    for i, (name, row) in enumerate(zip(NAMES, TABLE)):
        y = line - rh * (i + 0.5)
        c.label((x0 + 0.45, y), name, pos="center", size="footnotesize")
        c.label((x0 + 1.15, y), r"\chi(1) = " + str(DEG[i]), pos="center", size="scriptsize", color="muted")
        for j, (x, v) in enumerate(zip(xs, row)):
            if (i, j) in MARK:
                box = [(x - cw / 2 + 0.25, y - rh / 2 + 0.04), (x + cw / 2 - 0.25, y - rh / 2 + 0.04),
                       (x + cw / 2 - 0.25, y + rh / 2 - 0.04), (x - cw / 2 + 0.25, y + rh / 2 - 0.04)]
                c.region(box, color="accent", k=0.75, edge="accent", width=0.8)
            c.label((x, y), tex(v), pos="center", size="footnotesize")
