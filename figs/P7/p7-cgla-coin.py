"""P7, Chapter 10, fig:cgla-coin. The power of the best test of the size 0.05 for a fair coin, for n = 25, 100 and 400 tosses:
against the chance p of heads, and against h with p = 1/2 + h/sqrt n. The program checks the numbers of Section 10.1.
"""

from math import comb, sqrt
from statistics import NormalDist

from mhb.figlib import FULL, figure, tint

ALPHA = 0.05
Z = NormalDist().inv_cdf(1 - ALPHA)


def law(n, p):
    if p >= 1:
        return [0.0] * n + [1.0]
    return [comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]


def test(n):
    """The least k with P(S >= k) <= ALPHA, and the chance with which the test rejects for k - 1 heads."""
    q, tail, k = law(n, 0.5), 0.0, n + 1
    while tail + q[k - 1] <= ALPHA:
        k -= 1
        tail += q[k]
    return k, (ALPHA - tail) / q[k - 1]


def power(n, p):
    k, g = TESTS[n]
    q = law(n, p)
    return sum(q[k:]) + g * q[k - 1]


SIZES = {25: "dotted", 100: "dashed", 400: "solid"}
TESTS = {n: test(n) for n in SIZES}
assert [TESTS[n][0] for n in SIZES] == [18, 59, 217] and abs(TESTS[100][1] - 0.2551) < 5e-5
for n, v in ((25, 0.6571), (100, 0.6415), (400, 0.6400)):
    assert abs(power(n, 0.5 + 1 / sqrt(n)) - v) < 5e-5
assert abs(power(400, 0.6) - 0.9916) < 5e-5 and abs(power(25, 0.6) - 0.2591) < 5e-5

ALT = ("(a) Three rising curves over the chance p of heads from 0.5 to 0.9. All start at the height 0.05. The curve for 400 "
       "tosses rises fastest, then the one for 100, and the one for 25 is the slowest. (b) The same three curves over h from 0 to 2. Now they "
       "lie nearly on one curve, a wide pale one.")


@figure("p7-cgla-coin", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def coin(a, b):
    a.axes(0.5, 0.9, 0, 1.08, xlabel="p", ylabel="", xticks=[0.5, 0.6, 0.7, 0.8, 0.9], yticks=[0.05, 0.5, 1], over=0.02,
           zero="", origin=(0.5, 0))
    b.axes(0, 2, 0, 1, xlabel="h", ylabel="", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0.05, 0.5, 1], over=0.1, zero="")
    grid = [i / 50 for i in range(101)]
    b.curve([(h, NormalDist().cdf(2 * h - Z)) for h in grid], color=tint("accent", 0.65), width=4.0)
    for n, dash in SIZES.items():
        a.curve([(p, power(n, p)) for p in (0.5 + 0.004 * i for i in range(101))], dash=dash, color="ink", width=0.9)
        b.curve([(h, power(n, 0.5 + h / sqrt(n))) for h in grid], dash=dash, color="ink", width=0.9)
