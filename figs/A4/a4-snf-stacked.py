"""A4, Chapter 9, fig:snf-stacked. Stacked bases (thm:snf-stacked) for N spanned by (4, 2) and (2, 4) in Z^2.

The Smith normal form of [[4, 2], [2, 4]] is diag(2, 6), and P^{-1} has the columns e1 = (1, 2), e2 = (0, 1). So
2 e1 = (2, 4) and 6 e2 = (0, 6) span N. The program checks that both bases of N span the same set of points in the
window (a in N exactly when a is even and 6 divides b - 2a), that e1, e2 has determinant 1, and that both
parallelograms have area 12.
"""

from mhb.figlib import FULL, figure

X0, X1, Y0, Y1 = 0, 6, 0, 10
PTS = [(a, b) for a in range(X0, X1 + 1) for b in range(Y0, Y1 + 1)]


def in_n(p):
    a, b = p
    return a % 2 == 0 and (b - 2 * a) % 6 == 0


OLD = {(4 * s + 2 * t, 2 * s + 4 * t) for s in range(-12, 13) for t in range(-12, 13)}
NEW = {(2 * s, 4 * s + 6 * t) for s in range(-12, 13) for t in range(-12, 13)}
assert all(in_n(p) == (p in OLD) == (p in NEW) for p in PTS)
E1, E2 = (1, 2), (0, 1)
assert E1[0] * E2[1] - E1[1] * E2[0] == 1
assert abs(4 * 4 - 2 * 2) == 12 and abs(2 * 6 - 4 * 0) == 12

ALT = ("Two panels with the points of Z^2 for x from 0 to 6 and y from 0 to 10, small dots, and the points of N as "
       "large dots. Left: short arrows for the standard basis vectors and long arrows to (4, 2) and (2, 4), with the "
       "parallelogram on them shaded. Right: short arrows to e1 = (1, 2) and e2 = (0, 1), long arrows to 2 e1 = (2, 4) "
       "and 6 e2 = (0, 6), and the shaded parallelogram with corners 0, (2, 4), (2, 10) and (0, 6).")


def dots(c):
    c.view(X0 - 0.6, X1 + 0.6, Y0 - 0.6, Y1 + 0.6)
    for p in PTS:
        if in_n(p):
            c.point(p, color="accent", r=2.4)
        else:
            c.point(p, color="muted", r=1.0)


@figure("a4-snf-stacked", size=(FULL * 0.8, 3.5), panels=2, alt=ALT)
def stacked(left, right):
    for c in (left, right):
        dots(c)
    left.region([(0, 0), (4, 2), (6, 6), (2, 4)], color="accent", edge="accent", width=0.5)
    left.arrow((0, 0), (1, 0), color="ink", width=0.9)
    left.arrow((0, 0), (0, 1), color="ink", width=0.9)
    left.arrow((0, 0), (4, 2), color="accent", width=0.9, label="(4, 2)", pos="below right")
    left.arrow((0, 0), (2, 4), color="accent", width=0.9, label="(2, 4)", pos="above left")
    right.region([(0, 0), (2, 4), (2, 10), (0, 6)], color="accent", edge="accent", width=0.5)
    right.arrow((0, 0), (0, 6), color="accent", width=0.9, label="6e_2", pos="left")
    right.arrow((0, 0), (2, 4), color="accent", width=0.9, label="2e_1", pos="right")
    right.arrow((0, 0), (1, 2), color="ink", width=0.9, label="e_1", pos="right")
    right.arrow((0, 0), (0, 1), color="ink", width=0.9, label="e_2", pos="left")
