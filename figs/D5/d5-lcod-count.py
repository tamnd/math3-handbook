"""D5, Chapter 2, fig:lcod-count. The number of binary [6, k] codes for k = 0, ..., 6.

The heights are the Gaussian binomials [6 choose k] at q = 2, computed from the product formula with exact integers.
The program checks them against the recurrence [n, k] = [n-1, k-1] + 2^k [n-1, k], checks the symmetry in k and
6 - k, and checks the sum 2825 that the text gives.
"""

from mhb.figlib import WIDE, figure, tint


def gauss(n, k, q=2):
    num = den = 1
    for i in range(k):
        num *= q**n - q**i
        den *= q**k - q**i
    assert num % den == 0
    return num // den


N = [gauss(6, k) for k in range(7)]
assert N == [1, 63, 651, 1395, 651, 63, 1] and sum(N) == 2825
assert all(gauss(n, k) == gauss(n - 1, k - 1) + 2**k * gauss(n - 1, k) for n in range(2, 8) for k in range(1, n))

ALT = ("A bar chart of the number of binary linear codes of length 6 against the dimension k from 0 to 6. The bars "
       "have the heights 1, 63, 651, 1395, 651, 63 and 1, written above them, and are symmetric about k = 3.")


@figure("d5-lcod-count", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def count(c):
    for k, v in enumerate(N):
        c.polygon([(k - 0.32, 0), (k + 0.32, 0), (k + 0.32, v), (k - 0.32, v)], color="accent", width=0.6,
                  fill=tint("accent", 0.7))
        c.label((k, v), str(v), pos="above", size="footnotesize")
        c.label((k, 0), str(k), pos="below", size="footnotesize", gap=3)
    c.segment((-0.6, 0), (6.6, 0), color="ink", width=0.5)
    c.label((6.6, 0), "k", pos="right", size="footnotesize")
