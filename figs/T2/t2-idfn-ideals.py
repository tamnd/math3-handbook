"""T2, Chapter 3, fig:idfn-ideals. The ideals p2, p3 and p2 p3 = (1 + sqrt(-5)) of Z[sqrt(-5)] as sublattices.

Each is Z a + Z (b + s) with s = sqrt(-5). The program checks a | b^2 + 5, that the products of the bases of the first two
span the third, and that the third is the ideal of the multiples of 1 + s.
"""

import math

from mhb.figlib import FULL, figure

S = math.sqrt(5)
IDEALS = [(2, 1), (3, 1), (6, 1)]
X0, X1, Y0, Y1 = -2, 8, -1, 2


def member(t, x):
    return (x[0] - x[1] * t[1]) % t[0] == 0


def mul(x, y):
    return (x[0] * y[0] - 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


assert all((b * b + 5) % a == 0 for a, b in IDEALS)
P, Q, R = IDEALS
prods = [mul(x, y) for x in ((P[0], 0), (P[1], 1)) for y in ((Q[0], 0), (Q[1], 1))]
assert all(member(R, x) for x in prods)
minors = [abs(x[0] * y[1] - x[1] * y[0]) for x in prods for y in prods]
assert math.gcd(*minors) == 6                            # the span has index 6, so it is all of R
for x in range(-20, 21):
    for y in range(-20, 21):
        assert member(R, (x, y)) == ((x + 5 * y) % 6 == 0 and (y - x) % 6 == 0)

ALT = ("Three panels with the points of Z[sqrt(-5)] in grey and an ideal in colour. Left: every second point of each "
       "row, a chessboard pattern, with a cell of width 2. Middle: every third point, shifted by one from row to row, "
       "with a cell of width 3. Right: every sixth point, shifted by one, with a cell of width 6.")
NAMES = (r"$\mathfrak{p}_2$", r"$\mathfrak{p}_3$", r"$\mathfrak{p}_2\mathfrak{p}_3 = (1 + \sqrt{-5})$")


@figure("t2-idfn-ideals", size=(FULL, 1.6), panels=3, alt=ALT)
def plot(*cs):
    for c, (a, b), name in zip(cs, IDEALS, NAMES):
        c.region([(0, 0), (a, 0), (a + b, S), (b, S)], color="accent")
        for y in range(Y0, Y1 + 1):
            for x in range(X0, X1 + 1):
                if member((a, b), (x, y)):
                    c.point((x, y * S), color="accent", r=1.9)
                else:
                    c.point((x, y * S), color="muted", r=0.8)
        c.label((0, 0), "0", pos="below", size="scriptsize")
        c.caption = name
