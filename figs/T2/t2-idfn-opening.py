"""T2, Chapter 3, fig:idfn-opening. The six prime factors of (27) in Z[sqrt(-26)], in two rows of three.

q = (3, 1 + s) and q' = (3, 1 - s) with s = sqrt(-26). An ideal a Z + (b + s) Z is the pair (a, b). The program
multiplies ideals by reducing the products of their generators, and checks q q' = (3), q^3 = (1 + s), q'^3 = (1 - s),
and that q is not principal, because a^2 + 26 b^2 = 3 has no solution.
"""

from math import gcd

from mhb.figlib import WIDE, figure

D = 26


def mul(x, y):
    return (x[0] * y[0] - D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def hermite(gens):
    """The triple (c, b, a) of the lattice Z (b + c s) + Z a that the pairs u + v s in gens span."""
    row, a = (0, 0), 0
    for g in gens:
        while g[1]:
            k = row[1] // g[1]
            row, g = g, (row[0] - k * g[0], row[1] - k * g[1])
        a = gcd(a, g[0])
    c = abs(row[1])
    return c, (row[0] if row[1] > 0 else -row[0]) % a, a


def ideal(*gens):
    return hermite([mul(g, w) for g in gens for w in ((1, 0), (0, 1))])


def times(p, q):
    basis = [[(i[1], i[0]), (i[2], 0)] for i in (p, q)]
    return hermite([mul(x, y) for x in basis[0] for y in basis[1]])


Q, R = ideal((3, 0), (1, 1)), ideal((3, 0), (1, -1))
assert Q != R and Q == (1, 1, 3) and R == (1, 2, 3)
assert times(Q, R) == ideal((3, 0)) == (3, 0, 3)
assert times(Q, times(Q, Q)) == ideal((1, 1)) and times(R, times(R, R)) == ideal((1, -1))
assert mul((1, 1), (1, -1)) == (27, 0)
assert not [(a, b) for a in range(-2, 3) for b in range(-1, 2) if a * a + D * b * b == 3]

ALT = ("Six ideals in two rows and three columns. The upper row holds q three times, the lower row holds q' three "
       "times. Each column is shaded and has the number 3 below it. Each row has a frame and at its right end the "
       "number beta for the upper row and beta' for the lower row.")


@figure("t2-idfn-opening", size=(WIDE, 1.9), alt=ALT)
def plot(c):
    for i in range(3):
        c.region([(2 * i - 0.55, -0.75), (2 * i + 0.55, -0.75), (2 * i + 0.55, 1.95), (2 * i - 0.55, 1.95)],
                 color="accent")
        c.label((2 * i, 1.2), r"\mathfrak{q}", pos="center")
        c.label((2 * i, 0), r"\mathfrak{q}'", pos="center")
        c.label((2 * i, -0.8), "3", pos="below")
    for y, name in ((1.2, r"\beta"), (0, r"\beta'")):
        c.rounded_rect(-0.85, y - 0.42, 4.85, y + 0.42, 0.3, color="ink", width=0.8)
        c.label((4.95, y), name, pos="right")
