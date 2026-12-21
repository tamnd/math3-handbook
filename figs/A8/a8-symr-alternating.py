"""A8, Chapter 8, fig:symr-alternating. The self-conjugate partitions for 2 <= n <= 6, with their diagonal hooks.

The program finds the self-conjugate partitions of n = 2, ..., 6 and checks that they are (2, 1), (2, 2), (3, 1, 1) and
(3, 2, 1). For each it computes the diagonal hook lengths 2(lambda_i - i) + 1 and checks that they are distinct odd
numbers with sum n, the cycle lengths of the class of A_n that splits. It computes the degree chi^lambda(1) as the
number of fillings with increasing rows and columns and checks that half of it is 1, 1, 3, 8.
"""

import itertools

from mhb.figlib import FULL, figure, tint


def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        return [()]
    return [(k,) + r for k in range(min(n, m), 0, -1) for r in partitions(n - k, k)]


def conjugate(lam):
    return tuple(sum(1 for x in lam if x > j) for j in range(lam[0]))


def standard(lam):
    cells = [(i, j) for i, r in enumerate(lam) for j in range(r)]
    tot = 0
    for p in itertools.permutations(range(len(cells))):
        val = dict(zip(cells, p))
        if all(val[(i, j)] < val[(i, j + 1)] for (i, j) in cells if (i, j + 1) in val) and \
                all(val[(i, j)] < val[(i + 1, j)] for (i, j) in cells if (i + 1, j) in val):
            tot += 1
    return tot


SELF = [lam for n in range(2, 7) for lam in partitions(n) if conjugate(lam) == lam]
assert SELF == [(2, 1), (2, 2), (3, 1, 1), (3, 2, 1)]
HOOKS = {lam: [2 * (lam[i] - i) - 1 for i in range(len(lam)) if lam[i] > i] for lam in SELF}
assert all(sum(h) == sum(lam) and len(set(h)) == len(h) and all(x % 2 for x in h) for lam, h in HOOKS.items())
assert [HOOKS[lam] for lam in SELF] == [[3], [3, 1], [5], [5, 1]]
HALF = [standard(lam) // 2 for lam in SELF]
assert [standard(lam) for lam in SELF] == [2, 2, 6, 16] and HALF == [1, 1, 3, 8]
CLASS = [r"(1\,2\,3)", r"(1\,2\,3)", r"(1\,2\,3\,4\,5)", r"(1\,2\,3\,4\,5)"]
COLORS = ["series1", "series2"]

ALT = ("Four Young diagrams in a row: (2, 1), (2, 2), (3, 1, 1) and (3, 2, 1). In each, the first diagonal hook, the "
       "top row and the first column, has one tint, and the second hook, if there is one, has another. Below them: "
       "A_3, (1 2 3), degrees 1 and 1; A_4, (1 2 3), degrees 1 and 1; A_5, (1 2 3 4 5), degrees 3 and 3; A_6, "
       "(1 2 3 4 5), degrees 8 and 8.")


def hook_of(i, j):
    return min(i, j)


@figure("a8-symr-alternating", size=(FULL, 2.1), alt=ALT)
def alternating(c):
    b, gap = 0.5, 3.1
    for k, lam in enumerate(SELF):
        x0 = k * gap + (gap - b * lam[0]) / 2
        for i, r in enumerate(lam):
            for j in range(r):
                x, y = x0 + j * b, -i * b
                c.polygon([(x, y), (x + b, y), (x + b, y - b), (x, y - b)],
                          fill=tint(COLORS[hook_of(i, j)], 0.65), color="ink", width=0.8)
        xc = k * gap + gap / 2
        n = sum(lam)
        c.label((xc, -3 * b - 0.4), f"A_{n},\\ " + CLASS[k], pos="center", size="footnotesize")
        c.text((xc, -3 * b - 0.95), f"degrees {HALF[k]} and {HALF[k]}", pos="center", size="footnotesize",
               color="muted")
