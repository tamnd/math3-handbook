"""G25, Chapter 7, fig:shlt-counts. The six families of finite polar spaces of rank n, as a table.

For each family the table gives the dimension m of V, the form on W_0 and the number e. Then it gives the numbers of
singular points and of maximal totally singular subspaces for n = 2 and n = 3, with q = 2, and with q = 4 for the
Hermitian families. The program computes them from the formulas of thm:shlt-counts with exact integers: it writes
q = s^2 with s = 2 for the Hermitian families and counts exponents in halves, so q^{k/2} = s^k. It checks the numbers
against the output of examples/G25/polar (the test TestCounts).
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

# name, m, the form on W_0, e, q
FAMILIES = [
    ("alternating", "2n", "0", F(1), 2),
    ("quadratic, hyperbolic", "2n", "0", F(0), 2),
    ("quadratic, parabolic", "2n + 1", "x_0^2", F(1), 2),
    ("quadratic, elliptic", "2n + 2", "x_0^2 + x_0 y_0 + y_0^2", F(2), 2),
    ("Hermitian, even", "2n", "0", F(1, 2), 4),
    ("Hermitian, odd", "2n + 1", r"x_0^{s + 1}", F(3, 2), 4),
]


def power(q, x):
    """q^x for x in (1/2)Z with x >= 0, when q is a square or x is an integer."""
    if x.denominator == 1:
        return q ** int(x)
    s = {4: 2}[q]
    return s ** int(2 * x)


def points(q, n, e):
    num = (q ** n - 1) * (power(q, n + e - 1) + 1)
    assert num % (q - 1) == 0
    return num // (q - 1)


def maximal(q, n, e):
    out = 1
    for i in range(n):
        out *= power(q, i + e) + 1
    return out


ROWS = [(name, m, w, e, q, points(q, 2, e), maximal(q, 2, e), points(q, 3, e), maximal(q, 3, e))
        for name, m, w, e, q in FAMILIES]
# the numbers that the Go program prints (go test -run TestCounts -v in examples/G25/polar)
GO = [(15, 15, 63, 135), (9, 6, 35, 30), (15, 15, 63, 135), (27, 45, 119, 765), (45, 27, 693, 891),
      (165, 297, 2709, 38313)]
assert [r[5:] for r in ROWS] == GO


def efmt(e):
    return str(e.numerator) if e.denominator == 1 else "%d/%d" % (e.numerator, e.denominator)


# the x coordinates of the columns (centres, except the first one, which is left aligned)
X = [0.0, 4.75, 6.65, 8.15, 9.4, 10.9, 12.5, 14.1]
TOP = 0.0
ALT = ("A table with six rows: alternating; quadratic, hyperbolic; quadratic, parabolic; quadratic, elliptic; "
       "Hermitian, even; Hermitian, odd. The columns give m, the form on W_0, e, and the numbers of points and of "
       "maximal subspaces in rank 2 and in rank 3. Rank 2: 15 and 15, 9 and 6, 15 and 15, 27 and 45, 45 and 27, "
       "165 and 297. Rank 3: 63 and 135, 35 and 30, 63 and 135, 119 and 765, 693 and 891, 2709 and 38313.")


@figure("g25-shlt-counts", size=(FULL * 0.95, 2.3), alt=ALT)
def plot(a):
    right = X[-1] + 0.9
    a.label(((X[4] + X[5]) / 2, TOP + 0.9), r"n = 2", pos="center")
    a.label(((X[6] + X[7]) / 2, TOP + 0.9), r"n = 3", pos="center")
    a.segment((X[4] - 0.6, TOP + 0.62), (X[5] + 0.6, TOP + 0.62), width=0.5)
    a.segment((X[6] - 0.6, TOP + 0.62), (X[7] + 0.9, TOP + 0.62), width=0.5)
    a.text((X[0], TOP + 0.3), "family", pos="right")
    for x, h in zip(X[1:], ("m", "W_0", "e", r"\text{points}", r"\text{max.}", r"\text{points}", r"\text{max.}")):
        a.label((x, TOP + 0.3), h, pos="center")
    a.segment((X[0], TOP), (right, TOP), width=0.8)
    for k, row in enumerate(ROWS):
        y = TOP - 0.45 - 0.5 * k
        a.text((X[0], y), row[0], pos="right")
        a.label((X[1], y), row[1], pos="center")
        a.label((X[2], y), row[2], pos="center")
        a.label((X[3], y), efmt(row[3]), pos="center")
        for x, v in zip(X[4:], row[5:]):
            a.label((x, y), str(v), pos="center")
    a.segment((X[0], TOP - 0.45 - 0.5 * 5 - 0.3), (right, TOP - 0.45 - 0.5 * 5 - 0.3), width=0.8)
