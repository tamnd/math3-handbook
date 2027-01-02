"""D6, Chapter 5, fig:qsym-star. The star with three rays, one proper coloring, and its chromatic symmetric function.

The program counts the proper colorings of the star with colors 1, ..., 4 by the number of times each color is used.
It checks that the coloring with center 1 and leaves 2, 2, 3 is proper, that the coefficients of m_31, m_211 and
m_1111 are 1, 6 and 24 while m_22 and m_4 have coefficient 0, and that these coefficients agree with
e_211 - 2 e_22 + 5 e_31 + 4 e_4.
"""

from itertools import product


from mhb.figlib import FULL, figure

EDGES = [(0, 1), (0, 2), (0, 3)]


def proper(col):
    return all(col[u] != col[v] for u, v in EDGES)


def coefficient(shape):
    """The number of proper colorings in which color i is used shape[i - 1] times."""
    want = list(shape) + [0] * (4 - len(shape))
    return sum(1 for col in product(range(4), repeat=4) if proper(col) and [col.count(i) for i in range(4)] == want)


X = {lam: coefficient(lam) for lam in [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]}
assert proper((0, 1, 1, 2))
assert X == {(4,): 0, (3, 1): 1, (2, 2): 0, (2, 1, 1): 6, (1, 1, 1, 1): 24}


def e_coeff(mu, lam):
    """The coefficient of m_lam in e_mu: the 0-1 matrices with row sums mu and column sums lam."""
    def rec(rows, cols):
        if not rows:
            return 1 if all(x == 0 for x in cols) else 0
        r, rest = rows[0], rows[1:]
        total = 0
        for pick in product((0, 1), repeat=len(cols)):
            if sum(pick) == r and all(p <= c for p, c in zip(pick, cols)):
                total += rec(rest, [c - p for c, p in zip(cols, pick)])
        return total
    return rec(list(mu), list(lam))


E = {(2, 1, 1): 1, (2, 2): -2, (3, 1): 5, (4,): 4}
assert all(sum(k * e_coeff(mu, lam) for mu, k in E.items()) == X[lam] for lam in X)

CENTRE = (0.0, 0.0)
LEAVES = [(-0.75, 0.55), (0.75, 0.55), (0.0, -0.75)]
COLOURS = ["1", "2", "2", "3"]
SIDES = ["right", "left", "right", "right"]

ALT = ("A star graph: a center vertex joined to three leaves. The center has color 1, the upper left and upper right "
       "leaves have color 2, and the lower leaf has color 3. To the right stands the formula X_G = e_211 - 2 e_22 + "
       "5 e_31 + 4 e_4.")


@figure("d6-qsym-star", size=(FULL, 1.7), alt=ALT)
def star(c):
    for leaf in LEAVES:
        c.segment(CENTRE, leaf, width=0.6)
    for k, p in enumerate([CENTRE] + LEAVES):
        c.point(p, label=COLOURS[k], pos="above" if k in (1, 2) else SIDES[k], r=2.2, size="small")
    c.label((1.4, 0.0), r"X_{G} = e_{211} - 2e_{22} + 5e_{31} + 4e_{4}", pos="right", size="small")
