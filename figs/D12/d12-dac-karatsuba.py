"""D12, Chapter 3, fig:dac-karatsuba. Digit products of the school method and of Karatsuba's method.

For two numbers of n digits the school method makes n^2 digit products. Karatsuba's method with the cut 1
(alg:dac-karatsuba) makes K(n) products, with K(1) = 1 and K(n) = K(floor(n/2)) + 2 K(ceil(n/2)), the count of
KaratsubaProducts in examples/D12/divide. Both are drawn for n = 1, ..., 1024 on logarithmic scales. The method: the
program checks that K(2^k) = 3^k, that K(1024) = 59049 against 1048576, that K(n) < n^2 for all n >= 4 and that
K(n) <= 3 n^(log2 3) for all n <= 1024.
"""

import math

from mhb.figlib import FULL, figure, style

NMAX = 1024
K = [0, 1]
for n in range(2, NMAX + 1):
    K.append(K[n // 2] + 2 * K[n - n // 2])
assert all(K[2 ** k] == 3 ** k for k in range(11))
assert K[1024] == 59049 and 1024 ** 2 == 1048576
assert all(K[n] < n * n for n in range(4, NMAX + 1))
assert all(K[n] <= 3 * n ** math.log2(3) for n in range(1, NMAX + 1))

ALT = ("A plot with logarithmic scales: the number of digits n from 1 to 1024 across, the number of digit products "
       "from 1 to about a million upward. The school method gives a straight line of slope 2, ending at 1048576. "
       "Karatsuba's method gives a slightly jagged line of slope about 1.58, ending at 59049, with dots at the powers "
       "of 2. The two lines meet at small n and then separate.")


def P(n, v):
    return (math.log2(n), math.log2(v) / 2)


@figure("d12-dac-karatsuba", size=(FULL * 0.75, 2.4), aspect="auto", alt=ALT)
def karatsuba(c):
    c.axes(0, 10, 0, 10, xlabel="n", ylabel="", xticks=[0, 2, 4, 6, 8, 10],
           xticklabels=["1", "4", "16", "64", "256", "1024"], yticks=[0, 2.5, 5, 7.5, 10],
           yticklabels=["1", "32", "1024", "32768", "2^{20}"], zero="", grid=True)
    c.curve([P(n, n * n) for n in range(1, NMAX + 1)], color="ink", width=style.VECTOR)
    c.curve([P(n, K[n]) for n in range(1, NMAX + 1)], color="accent", width=style.VECTOR)
    for k in range(11):
        c.point(P(2 ** k, 3 ** k), color="accent", r=1.6)
    c.label(P(256, 256 * 256), r"n^2", pos="above left", size="footnotesize", gap=3)
    c.label(P(1024, 59049), r"59049", pos="below", size="footnotesize", color="accent", gap=4)
    c.label(P(64, 729), r"\text{Karatsuba}", pos="below right", size="footnotesize", color="accent", gap=4)
    c.label((0, 10.6), r"\text{digit products}", pos="right", size="footnotesize", gap=3)
