"""G8, Chapter 4, fig:rcur-count.

The numbers that describe a metric at a point in dimension n. (a) For n = 2, 3, 4: the n(n+1)/2 values, the n^2(n+1)/2
first derivatives and the n^2(n+1)^2/4 second derivatives, each with the part that a change of coordinates removes:
all values, all first derivatives, and n C(n+2, 3) of the second derivatives. (b) For n = 2 to 6: the rest
n^2(n^2-1)/12.

The program checks the count @eq:rcur-count for n = 1 to 20, and the rests 1, 6, 20, 50, 105. It also checks for n = 2, 3, 4
that the linear map from the coefficients c to the changes of the second derivatives is injective.
"""

import itertools
import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def counts(n):
    s = n * (n + 1) // 2
    return s, n * s, s * s, n * math.comb(n + 2, 3)


REST = [counts(n)[2] - counts(n)[3] for n in range(2, 7)]
assert REST == [1, 6, 20, 50, 105]
assert all(12 * (counts(n)[2] - counts(n)[3]) == n * n * (n * n - 1) for n in range(1, 21))
assert [counts(n) for n in (2, 3, 4)] == [(3, 6, 9, 8), (6, 18, 36, 30), (10, 40, 100, 80)]


def rank(n):
    """The rank of c -> c^j_{ikl} + c^i_{jkl} on the coefficients c^i_{klm} that are symmetric in k, l, m."""
    cols = {(i, t): k for k, (i, t) in enumerate(
        (i, t) for i in range(n) for t in itertools.combinations_with_replacement(range(n), 3))}
    rows = []
    for i, j in itertools.combinations_with_replacement(range(n), 2):
        for k, l in itertools.combinations_with_replacement(range(n), 2):
            r = np.zeros(len(cols))
            r[cols[j, tuple(sorted((i, k, l)))]] += 1
            r[cols[i, tuple(sorted((j, k, l)))]] += 1
            rows.append(r)
    return np.linalg.matrix_rank(np.array(rows))


assert all(rank(n) == counts(n)[3] for n in (2, 3, 4))
ALT = ("Two bar charts. On the left three groups of three bars for n = 2, 3, 4. All bars are grey except the top of the "
       "third bar in each group, with 1, 6 and 20 numbers. On the right five bars for n = 2 to 6 with the heights 1, 6, "
       "20, 50 and 105.")


@figure("g8-rcur-count", size=(FULL, 2.3), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def count(a, b):
    grey, acc = tint("muted", 0.65), tint("accent", 0.25)
    p = Plot(a, (0, 3), (0, 110), W=3.4, xticks=[(0.5, "n = 2"), (1.5, "n = 3"), (2.5, "n = 4")],
             yticks=[(50, "50"), (100, "100")])
    for i, n in enumerate((2, 3, 4)):
        v, d, h, c = counts(n)
        for k, (total, gone) in enumerate(((v, v), (d, d), (h, c))):
            x = i + 0.5 + 0.27 * (k - 1)
            p.bar(x, 0.24, 0, gone, grey, edge="muted")
            if total > gone:
                p.bar(x, 0.24, gone, total, acc)
            p.label((x, total), str(total), pos="above", gap=2)
    q = Plot(b, (1.4, 6.6), (0, 110), xticks=[(n, str(n)) for n in range(2, 7)], yticks=[(50, "50"), (100, "100")],
             xlabel="n")
    for n, r in zip(range(2, 7), REST):
        q.bar(n, 0.6, 0, r, acc)
        q.label((n, r), str(r), pos="above", gap=2)
