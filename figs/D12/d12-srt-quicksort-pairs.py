"""D12, Chapter 2, fig:srt-quicksort-pairs. The probability that quicksort compares the i-th and the j-th smallest keys.

For n = 10 keys z_1 < ... < z_10, the cell in row i and column j > i is shaded by the probability 2/(j - i + 1) that
randomized quicksort compares z_i and z_j; the number in the cell is that probability for j = i + 1, ..., i + 3. The
method: the program computes the probabilities exactly with fractions, from the rule that a call on z_a..z_b picks each
of its keys as the pivot with probability 1/(b - a + 1), checks them against 2/(j - i + 1) for n = 10, and checks that
their sum is 2(n + 1)H_n - 4n = 30791/1260, about 24.44, for n = 10, the mean of thm:srt-quicksort-expected.
"""

from fractions import Fraction
from functools import lru_cache

from mhb.figlib import FULL, figure, style, tint

N = 10


@lru_cache(maxsize=None)
def compared(a, b, i, j):
    """The probability that a call of quicksort on z_a, ..., z_b compares z_i and z_j, for a <= i < j <= b."""
    p = Fraction(0)
    m = b - a + 1
    for k in range(a, b + 1):
        if k in (i, j):
            p += Fraction(1, m)
        elif k < i:
            p += Fraction(1, m) * compared(k + 1, b, i, j)
        elif k > j:
            p += Fraction(1, m) * compared(a, k - 1, i, j)
    return p


P = {(i, j): compared(1, N, i, j) for i in range(1, N + 1) for j in range(i + 1, N + 1)}
assert all(p == Fraction(2, j - i + 1) for (i, j), p in P.items())
H = sum(Fraction(1, k) for k in range(1, N + 1))
assert sum(P.values()) == 2 * (N + 1) * H - 4 * N
MEAN = sum(P.values())

ALT = ("A triangle of shaded square cells above the diagonal of a 10 by 10 grid, rows i from 1 to 10 downward and "
       "columns j across. The cells next to the diagonal are darkest, with probability 1, and the shade fades to the "
       "upper right corner, where the cell of z_1 and z_10 has probability 1/5. Along each diagonal the shade is "
       "constant.")

S = 0.3


@figure("d12-srt-quicksort-pairs", size=(FULL * 0.6, 2.6), alt=ALT)
def pairs(c):
    for (i, j), p in P.items():
        x, y = (j - 1) * S, -(i - 1) * S
        c.polygon([(x, y), (x + S, y), (x + S, y - S), (x, y - S)], color="white", width=style.CTRL,
                  fill=tint("accent", 1 - 0.85 * float(p)))
        if j - i <= 3:
            t = "1" if p == 1 else rf"\tfrac{{{p.numerator}}}{{{p.denominator}}}"
            c.label((x + S / 2, y - S / 2), t, pos="center", size="scriptsize",
                    color="white" if p > Fraction(1, 2) else "ink")
    for k in range(1, N + 1):
        c.label(((k - 0.5) * S, 0.02), str(k), pos="above", size="scriptsize", color="muted", gap=1)
        c.label((-0.02, -(k - 0.5) * S), str(k), pos="left", size="scriptsize", color="muted", gap=1)
    c.label((N * S / 2, 0.3), "j", pos="above", size="footnotesize")
    c.label((-0.35, -N * S / 2), "i", pos="left", size="footnotesize")
