"""N3, Chapter 1, fig:ms-p-adic-tree.

The closed 2-adic balls in the integers as a binary tree. The ball of radius 2^-k about a is the class a + 2^k Z; it
splits into the two balls of radius 2^-(k+1) about a and about a + 2^k. Two balls are nested or disjoint.

The method: the program builds the classes modulo 1, 2, 4 and 8, checks for the integers from -64 to 63 that
|x - a|_2 <= 2^-k exactly when x is in a + 2^k Z, and checks that each class splits into its two children.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def abs2(n):
    return Fraction(0) if n == 0 else Fraction(1, 2 ** v2(n))


LEVELS = [[0], [0, 1], [0, 2, 1, 3], [0, 4, 2, 6, 1, 5, 3, 7]]
for k, row in enumerate(LEVELS):
    assert sorted(row) == list(range(2 ** k))
    for a in row:
        assert all((abs2(x - a) <= Fraction(1, 2 ** k)) == ((x - a) % 2 ** k == 0) for x in range(-64, 64))
    if k:
        for i, a in enumerate(LEVELS[k - 1]):
            assert {row[2 * i], row[2 * i + 1]} == {a, a + 2 ** (k - 1)}
ALT = ("A binary tree with four levels. The root is Z, the ball of radius 1. Its two children are 2Z and 1 + 2Z, "
       "the balls of radius 1/2. Their children are 4Z, 2 + 4Z, 1 + 4Z and 3 + 4Z, of radius 1/4. The eight leaves "
       "are the classes modulo 8, of radius 1/8, in the order 0, 4, 2, 6, 1, 5, 3, 7. A column at the left gives "
       "the radius of each level.")


def name(a, k):
    if k == 0:
        return r"\mathbb{Z}"
    m = 2 ** k
    return (rf"{m}\mathbb{{Z}}" if a == 0 else rf"{a} + {m}\mathbb{{Z}}")


@figure("n3-ms-p-adic-tree", size=(FULL, 2.3), aspect="auto", alt=ALT)
def tree(c):
    W = 8.0
    c.view(-1.6, W + 0.2, -0.5, 3.5)
    xy = {}
    for k, row in enumerate(LEVELS):
        y = 3 - k
        for i, a in enumerate(row):
            x = (i + 0.5) * W / len(row)
            xy[(k, i)] = (x, y)
            if k:
                c.segment(xy[(k - 1, i // 2)], (x, y), color="muted", width=0.6)
        c.label((-0.9, y), "1" if k == 0 else rf"\tfrac{{1}}{{{2 ** k}}}", pos="center", size="footnotesize")
    c.text((-0.9, 3.45), "radius", size="footnotesize")
    for (k, i), p in xy.items():
        c.point(p, color="accent", r=1.8)
        c.label(p, name(LEVELS[k][i], k), pos="above" if k < 3 else "below", size="footnotesize", halo=True)
