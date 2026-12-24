"""P8, Chapter 12, fig:gnc-two-sums. The terms 2^(n/2) d(t, T_n) for the tree with h = 3.

A leaf of v_k has the distance 2^(-k/2) from the leaf x for n <= k and the distance 0 for n > k. The program builds the
tree, checks the distances and the sizes of the sets T_n, and computes the sums of the rows and the largest number of
each column.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

H = 3
LEAVES = [(k, i) for k in range(H + 1) for i in range(2 ** 2**k)] + [(H, -1)]
X = LEAVES[-1]


def d(s, t):
    return 0.0 if s == t else 2 ** (-min(s[0], t[0]) / 2)


ROWS = np.zeros((H + 1, H + 1))
for n in range(H + 2):
    net = [X] + ([t for t in LEAVES if t[0] < n and t != X] if n else [])
    assert len(net) <= (2 ** 2**n if n else 1)
    for k in range(H + 1):
        far = {min(d(t, s) for s in net) for t in LEAVES[:-1] if t[0] == k and t[1] < 5}
        assert len(far) == 1
        if n <= H:
            ROWS[k, n] = 2 ** (n / 2) * far.pop()
        else:
            assert far == {0.0}
for k in range(H + 1):
    assert np.allclose(ROWS[k], [2 ** ((n - k) / 2) if n <= k else 0 for n in range(H + 1)])
SUMS, TOPS = ROWS.sum(axis=1), ROWS.max(axis=0)
assert np.allclose(SUMS, [1, 1.707, 2.207, 2.561], atol=1e-3) and np.allclose(TOPS, 1)
assert math.isclose(TOPS.sum(), 4)

ALT = ("A table with four rows k = 0 to 3 and four columns n = 0 to 3. The diagonal has the number 1, the numbers get "
       "smaller to the left of it, and there are zeros to the right. The row sums are 1, 1.71, 2.21 and 2.56. Below each "
       "column is the maximum 1, and the sum of the maxima is 4.")


def short(v):
    return "0" if v == 0 else f"{v:.2f}".rstrip("0").rstrip(".")


@figure("p8-gnc-two-sums", size=(0.8 * FULL, 1.75), aspect="auto", alt=ALT)
def two_sums(c):
    c.view(-1.3, 5.6, -5.5, 0.9)
    for n in range(H + 1):
        c.label((n, 0.45), f"n = {n}", pos="center", size="footnotesize")
        c.label((n, -4.75), short(TOPS[n]), pos="center", size="footnotesize")
    for k in range(H + 1):
        c.label((-0.95, -k - 0.5), f"k = {k}", pos="center", size="footnotesize")
        c.label((4.75, -k - 0.5), short(SUMS[k]), pos="center", size="footnotesize",
                color="accent" if k == H else "ink")
        for n in range(H + 1):
            if n <= k:
                c.polygon([(n - 0.5, -k - 1), (n + 0.5, -k - 1), (n + 0.5, -k), (n - 0.5, -k)], fill="light",
                          color="light", width=0.2)
            c.label((n, -k - 0.5), short(ROWS[k, n]), pos="center", size="footnotesize",
                    color="ink" if n <= k else "muted")
    for y in (0, -4):
        c.segment((-1.3, y), (5.5, y), color="ink", width=0.7)
    for x in (-0.5, 3.6):
        c.segment((x, 0.8), (x, -5.4), color="ink", width=0.7)
    c.label((4.75, 0.45), "sum", pos="center", size="footnotesize", math=False)
    c.label((-0.95, -4.75), "max", pos="center", size="footnotesize", math=False)
    c.label((4.75, -4.75), "4", pos="center", size="footnotesize", color="accent")
