"""T2, Chapter 11, fig:padl-digits. The sum and the product of 1/3 and 7/2 in Q_5 with six digits.

The digits are computed from the residues modulo 5^6, and the program checks that the columns with the carries give the
digits of 23/6 and 7/6.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

N, P = 6, 5


def digits(x):
    r = x.numerator * pow(x.denominator, -1, P ** N) % P ** N
    return [r // P ** i % P for i in range(N)]


def add(rows):
    """Column addition: the digits (None is an empty place) and the carries into each column."""
    out, carry = [], [0]
    for i in range(N):
        s = carry[i] + sum(r[i] or 0 for r in rows)
        out.append(s % P)
        carry.append(s // P)
    return out, carry[:N]


A, B = F(1, 3), F(7, 2)
DA, DB = digits(A), digits(B)
assert DA == [2, 3, 1, 3, 1, 3] and DB == [1, 3, 2, 2, 2, 2]
TOTAL, CARRY = add([DA, DB])
assert TOTAL == digits(A + B) == [3, 1, 4, 0, 4, 0] and A + B == F(23, 6)
PART = []
for j, d in enumerate(DB):
    PART.append([None] * j + digits(d * A)[:N - j])
PRODUCT, CARRY2 = add(PART)
assert PRODUCT == digits(A * B) == [2, 4, 0, 4, 0, 4] and A * B == F(7, 6)

ALT = ("Two calculations in columns. On the left the digits 313132 of one third and 222231 of seven halves are added, "
       "with the result 040413 and the carries above the columns. On the right the same numbers are multiplied with "
       "six partial products, each shifted by one place, and the result is 404042.")
assert "".join(map(str, DA[::-1])) == "313132" and "".join(map(str, DB[::-1])) == "222231"
assert "".join(map(str, TOTAL[::-1])) == "040413" and "".join(map(str, PRODUCT[::-1])) == "404042"


@figure("t2-padl-digits", size=(FULL, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.6, 15.0, -11.35, 0.5)

    def row(x0, y, ds, name=None, color="ink", size="small"):
        for i, d in enumerate(ds):
            if d is not None:
                c.label((x0 + N - 1 - i, y), str(d), pos="center", color=color, size=size)
        if name:
            c.label((x0 - 0.35, y), name + r" = \cdots", pos="left", size="footnotesize", gap=0)

    def carries(x0, y, cs):
        row(x0, y, [d or None for d in cs], color="accent", size="scriptsize")

    def rule(x0, y):
        c.segment((x0 - 0.5, y), (x0 + N - 0.5, y), color="ink", width=0.7)

    carries(0, 0, CARRY)
    row(0, -1, DA, r"\tfrac13")
    row(0, -2.1, DB, r"\tfrac72")
    c.label((-2.45, -2.1), "+", pos="center")
    rule(0, -2.75)
    row(0, -3.45, TOTAL, r"\tfrac{23}{6}")

    x0 = 9
    row(x0, 0, DA, r"\tfrac13")
    row(x0, -1.1, DB, r"\tfrac72")
    c.label((x0 - 2.45, -1.1), r"\times", pos="center")
    rule(x0, -1.75)
    carries(x0, -2.35, CARRY2)
    for j, r in enumerate(PART):
        row(x0, -3.3 - 1.05 * j, r, color="muted")
    rule(x0, -9.2)
    row(x0, -10.0, PRODUCT, r"\tfrac76")
