"""F8, Chapter 11, fig:mcat-few-types. The places of a tuple against a countable subset of a well-order.

The place of j against X is the least x in X with x >= j together with the answer to "x = j?", or infinity. The
program computes the places of the two tuples of the picture and checks that equal places give equal order patterns.
"""

from itertools import product

from mhb.figlib import FULL, figure

N, X = 14, [1, 6, 10]
J, K = (3, 6, 11), (5, 6, 13)


def place(j):
    above = [x for x in X if x >= j]
    return (min(above), min(above) == j) if above else "infinity"


assert [place(j) for j in J] == [place(k) for k in K] == [(6, False), (6, True), "infinity"]
sign = lambda u, v: (u > v) - (u < v)
for j, k in product(range(N), repeat=2):
    assert (place(j) == place(k)) == all(sign(j, x) == sign(k, x) for x in X)

ALT = ("Fourteen points in a row, the elements of a part of a well-order. Three of them are filled and named "
       "x_0, x_1, x_2: they are the elements of X. Above the row stands the tuple j with three entries: the "
       "first between x_0 and x_1, the second equal to x_1, the third after x_2. Below the row stands the tuple "
       "j' with entries in the same places.")


@figure("f8-mcat-few-types", size=(FULL * 0.95, 1.9), alt=ALT)
def few_types(c):
    dx = 1.0
    c.segment((-0.6, 0), (N - 0.4, 0), color="muted", width=0.6)
    for k in range(N):
        if k in X:
            c.point((k * dx, 0), r=3.0, color="accent")
            c.label((k * dx, 0), f"x_{X.index(k)}", pos="below right", size="footnotesize", gap=4, color="accent")
        else:
            c.point((k * dx, 0), r=2.0, hollow=True)
    for tup, side, name in ((J, 1, "j"), (K, -1, "j'")):
        for m, j in enumerate(tup):
            c.arrow((j * dx, 1.15 * side), (j * dx, 0.22 * side), width=0.7)
            c.label((j * dx, 1.15 * side), f"{name}_{m + 1}", pos="above" if side > 0 else "below", size="footnotesize",
                    gap=2)
