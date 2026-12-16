"""F3, Chapter 9, fig:club-ramsey. A colouring of pairs and a homogeneous set.

The pair {n, m} with n < m <= 11 has colour 1 when n + m is prime. The set H = {2, 4, 6, 8, 10} is homogeneous of
colour 0, and its pairs are ringed.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, tint

M = 11


def prime(k):
    return k > 1 and all(k % d for d in range(2, int(k ** 0.5) + 1))


def colour(n, m):
    return 1 if prime(n + m) else 0


H = [2, 4, 6, 8, 10]
assert all(colour(n, m) == 0 for n, m in combinations(H, 2))
assert colour(0, 2) == 1 and colour(1, 2) == 1

ALT = ("A triangular table of squares, with columns n from 0 to 10 and rows m from 1 to 11, one square for each pair n "
       "less than m. A square is filled when n + m is prime and empty when it is not. The ten squares of the pairs of "
       "{2, 4, 6, 8, 10} are ringed in colour; all of them are empty.")


@figure("f3-club-ramsey", size=(FULL * 0.75, 3.2), alt=ALT)
def ramsey(c):
    h = 0.36
    for m in range(1, M + 1):
        c.label((-0.9, m), str(m), pos="center", size="scriptsize")
        for n in range(m):
            sq = [(n - h, m - h), (n + h, m - h), (n + h, m + h), (n - h, m + h)]
            c.polygon(sq, color="muted", width=0.4, fill=tint("ink", 0.45) if colour(n, m) else None)
    for n in range(M):
        c.label((n, 0), str(n), pos="center", size="scriptsize")
    c.label((M / 2 - 0.5, -0.8), "n", pos="center", size="footnotesize")
    c.label((-1.8, M / 2 + 0.5), "m", pos="center", size="footnotesize")
    for n, m in combinations(H, 2):
        c.circle((n, m), 0.5, color="accent", width=0.8)
