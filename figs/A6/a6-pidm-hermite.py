"""A6, Chapter 4, fig:pidm-hermite. The subgroup of Z^2 spanned by (3, 1) and (1, 3), with two of its bases.

The program checks that the index is |det| = 8, that (1, 3) and (0, 8) lie in the subgroup and span it (the change of
basis matrix is unimodular), that (1, 3), (0, 8) is the only basis of the form (a, b), (0, d) with a, d > 0 and
0 <= b < d, by a search over all such pairs with ad = 8, and that the subgroup is the set of (x, y) with
y = 3x mod 8 on a box of points.
"""

from mhb.figlib import FULL, figure

U, V = (3, 1), (1, 3)
H1, H2 = (1, 3), (0, 8)


def det(p, q):
    return p[0] * q[1] - p[1] * q[0]


def solve(p):
    """(s, t) with p = s U + t V, as a pair of fractions given by numerators over det(U, V)."""
    return det(p, V), det(U, p)


N = det(U, V)
assert N == 8


def member(p):
    s, t = solve(p)
    return s % N == 0 and t % N == 0


assert member(H1) and member(H2) and abs(det(H1, H2)) == N
assert all(member(p) == ((p[1] - 3 * p[0]) % 8 == 0) for p in [(x, y) for x in range(-9, 10) for y in range(-9, 10)])
HB = [((a, b), (0, d)) for a in range(1, 9) for d in range(1, 9) if a * d == N for b in range(d)
      if member((a, b)) and member((0, d))]
assert HB == [(H1, H2)]

X0, X1, Y0, Y1 = -1, 4, -1, 11
PTS = [(x, y) for x in range(X0, X1 + 1) for y in range(Y0, Y1 + 1)]

ALT = ("Two panels with the same integer points, x from -1 to 4 and y from -1 to 11. The points of the subgroup, "
       "those with y congruent to 3x mod 8, are drawn larger. Left: arrows from the origin to (3, 1) and (1, 3), and "
       "the tinted parallelogram with corners (0, 0), (3, 1), (4, 4), (1, 3). Right: arrows from the origin to "
       "(1, 3) and (0, 8), and the tinted parallelogram with corners (0, 0), (1, 3), (1, 11), (0, 8). Both have area "
       "8.")


def panel(c, p, q, color, where):
    """Draw one basis; where gives the label places, chosen so that no grid point lies under a label."""
    c.region([(0, 0), p, (p[0] + q[0], p[1] + q[1]), q], color=color)
    for z in PTS:
        big = member(z)
        c.point(z, r=2.0 if big else 0.9, color="ink" if big else "muted")
    for z, pos in zip((p, q), where):
        c.arrow((0, 0), z, color=color, width=0.8)
        c.label(z, f"({z[0]}, {z[1]})", pos=pos, size="scriptsize", color=color)
    c.view(X0 - 0.5, X1 + 0.5, Y0 - 0.5, Y1 + 0.5)


@figure("a6-pidm-hermite", size=(FULL, 3.4), panels=2, alt=ALT)
def hermite(left, right):
    panel(left, U, V, "series1", ("below right", "above left"))
    panel(right, H1, H2, "series2", ("below right", "above left"))
