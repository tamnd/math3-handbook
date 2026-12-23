"""N13, Chapter 8, fig:hhs-growth. The norm of H(1_[0, 1] - 1_[N, N+1]) in L^1 for N = 1, 2, 4, ..., 2^20.

The norm is 4 F(x_2) with the primitive F of the transform. The program checks the three values of the text for N = 10, 100, 1000,
and that the slope between N = 2^19 and N = 2^20 is 4/pi times log 2 to six digits.
"""

import math

from mhb.figlib import FULL, figure


def big_l(t):
    return t * math.log(abs(t)) if t else 0.0


def norm(n):
    s = (n + 1 + math.sqrt(n * n + 1)) / 2
    # x_2 - N without the loss of digits for large N
    d = (1 + 1 / (math.sqrt(n * n + 1) + n)) / 2
    # L(s) - L(s - 1) = log s + (s - 1) log(s / (s - 1))
    return 4 / math.pi * (math.log(s) - (s - 1) * math.log1p(-1 / s) - big_l(d) + big_l(d - 1))


for n, v in ((10, "5.0886"), (100, "8.0193"), (1000, "10.9510")):
    assert f"{norm(n):.4f}" == v
assert abs(norm(2 ** 20) - norm(2 ** 19) - 4 / math.pi * math.log(2)) < 1e-6

ALT = ("Dots that rise from 2.2 at N = 1 to 19.8 at N = 2 to the power 20, against the logarithm of N. From N = 8 on they lie on a "
       "straight line.")


@figure("n13-hhs-growth", size=(FULL * 0.95, 2.1), aspect="auto", alt=ALT)
def growth(c):
    c.axes(0, 6.3, 0, 21, xlabel="N", ylabel=r"\|Hf_N\|_1", xticks=[0, 1, 2, 3, 4, 5, 6],
           xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5", "10^6"], yticks=[5, 10, 15, 20], origin=(0, 0), zero="", over=0.2)
    c.path([(u, 4 / math.pi * (u * math.log(10) + 1 + math.log(2))) for u in (0, 6.3)], color="ink", width=0.8)
    for k in range(21):
        c.point((k * math.log10(2), norm(2 ** k)), color="accent", r=1.7)
