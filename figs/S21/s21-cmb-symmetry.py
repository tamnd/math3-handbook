"""S21, Chapter 3, fig:cmb-symmetry. The 10 subsets of 2 elements of {1, ..., 5}, one in each column of 5 dots:
the chosen dots are filled, and the hollow dots in the same column are the matching subset of 3 elements."""

from itertools import combinations
from math import comb

from mhb.figlib import FULL, figure


@figure("s21-cmb-symmetry", size=(FULL, 1.6), alt="Ten columns of five dots, numbered 1 to 5 from the top. In each column two dots are filled and three are hollow. The filled pairs are 12, 13, 14, 15, 23, 24, 25, 34, 35 and 45, and the hollow triples are 345, 245, 235, 234, 145, 135, 134, 125, 124 and 123.")
def symmetry(c):
    pairs = list(combinations(range(1, 6), 2))
    rests = [tuple(x for x in range(1, 6) if x not in p) for p in pairs]
    assert len(pairs) == comb(5, 2) == comb(5, 3) == 10
    assert len(set(rests)) == 10 and all(len(r) == 3 for r in rests)
    for i in range(1, 6):
        c.label((-0.45, -0.25 * i), str(i), pos="center", size="footnotesize")
    for j, (p, r) in enumerate(zip(pairs, rests)):
        x = 0.5 * j
        for i in range(1, 6):
            c.point((x, -0.25 * i), color="accent" if i in p else "ink", hollow=i not in p, r=2.2)
