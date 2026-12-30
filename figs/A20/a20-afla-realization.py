"""A20, Chapter 5, fig:afla-realization. The layers t^n sl_3 of the loop algebra of sl_3, n = -1, 0, 1, placed by the
degree j = 3n + ht(alpha) of t^n E_ij, where E_ij has the root alpha = eps_i - eps_j of height j - i, and the diagonal
matrices have height 0. Here 3 = 1 + ht(theta) is the Coxeter number. The program lists the matrix units of sl_3 with
their heights, counts the dimension of each degree j in each layer and in total, and checks: in each layer the heights
-2, -1, 0, 1, 2 have the dimensions 1, 2, 2, 2, 1; the total dimension of degree j is 2 for j divisible by 3 and 3
otherwise; degree 1 is spanned by E_12, E_23 in layer 0 and t E_31 in layer 1, the elements e_1, e_2, e_0."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

N, COX = 3, 3
BASIS = [(i, j) for i in range(1, N + 1) for j in range(1, N + 1) if i != j]
HEIGHT = {(i, j): j - i for i, j in BASIS}
DIMS = {k: sum(1 for b in BASIS if HEIGHT[b] == k) for k in range(-2, 3)}
DIMS[0] = N - 1
assert [DIMS[k] for k in range(-2, 3)] == [1, 2, 2, 2, 1]
LAYERS = (-1, 0, 1)
POINTS = {(n, COX * n + k): DIMS[k] for n in LAYERS for k in range(-2, 3)}


def total(j):
    return sum(DIMS[j - COX * n] for n in range(-5, 6) if -2 <= j - COX * n <= 2)


assert all(total(j) == (2 if j % 3 == 0 else 3) for j in range(-6, 7))
DEG1 = sorted((n, b) for n in range(-2, 3) for b in BASIS if COX * n + HEIGHT[b] == 1)
assert DEG1 == [(0, (1, 2)), (0, (2, 3)), (1, (3, 1))]

ALT = ("Three rows of dots for the layers n = 1, 0, -1 of the loop algebra of sl_3, from top to bottom. The horizontal "
       "coordinate is the degree j = 3n + height. Each row covers five degrees, 3n - 2 to 3n + 2, with one, two, two, "
       "two and one dots stacked. A shaded column at j = 1 contains two dots in row 0, e_1 and e_2, and one dot in "
       "row 1, labelled e_0; a shaded column at j = -1 contains f_1 and f_2 in row 0 and the dot f_0 in row -1. "
       "Two bottom lines give the degree j and the total dimension of each degree: 2 at the multiples of 3 and 3 elsewhere.")


@figure("a20-afla-realization", size=(FULL, 2.7), alt=ALT)
def draw(c):
    c.view(-6.6, 5.6, -2.45, 1.75)
    for j in (1, -1):
        c.region([(j - 0.35, -1.45), (j + 0.35, -1.45), (j + 0.35, 1.45), (j - 0.35, 1.45)], color="accent", k=0.85)
    for (n, j), dim in POINTS.items():
        for s in range(dim):
            c.point((j, n + 0.18 * (s - (dim - 1) / 2)), r=1.9)
    for n in LAYERS:
        c.label((-5.6, n), "n = %d" % n, pos="left", size="scriptsize")
    for j in range(-5, 6):
        c.label((j, -1.78), str(total(j)), pos="center", size="scriptsize")
        c.label((j, -2.2), str(j), pos="center", size="scriptsize")
    c.label((-6.0, -1.78), r"\dim", pos="center", size="scriptsize")
    c.label((-6.0, -2.2), "j", pos="center", size="scriptsize")
    c.label((1, 1.05), r"e_0", pos="above", size="scriptsize")
    c.label((-1, -1.05), r"f_0", pos="below", size="scriptsize")
