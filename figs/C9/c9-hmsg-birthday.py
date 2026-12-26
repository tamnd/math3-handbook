"""C9, Chapter 4, fig:hmsg-birthday. The probability of a collision against the number of tries, for 32 bits.

For N = 2^32 equally likely values the program computes q_n, the probability that n tries give n different values,
as the product of the factors 1 - i/N. It asserts that the probability 1 - q_n of a collision passes 1/2 between
77163 and 77164 tries, that the mean number of tries, the sum of all q_n, is 82137.86 up to 0.01, and that
1 - q_n lies between 1 - exp(-n(n-1)/(2N)) and n(n-1)/(2N) for every n.
"""

from math import exp, fsum, log1p, pi, sqrt

from mhb.figlib import figure, style

N = 2 ** 32
M = 400_000
Q = [1.0]
s = 0.0
for i in range(M):
    s += log1p(-i / N)
    Q.append(exp(s))
MEAN = fsum(Q)
HALF = next(n for n in range(M + 1) if 1 - Q[n] >= 0.5)
assert HALF == 77164 and Q[M] < 1e-8
assert abs(MEAN - 82137.86) < 0.01 and abs(sqrt(pi * N / 2) - 82137.195) < 1e-3
for n in range(0, M + 1, 97):
    pairs = n * (n - 1) / (2 * N)
    assert 1 - exp(-pairs) - 1e-12 <= 1 - Q[n] <= pairs + 1e-12

ALT = ("An S-shaped curve: the probability of a collision among n tries of 32 bits, for n from 0 to 250,000. It is "
       "near 0 up to 20,000 tries, passes one half at 77,164 tries, and is near 1 after 200,000 tries. A dashed "
       "curve, the bound n(n-1)/2N, lies above it and reaches 1 at about 92,700 tries. A dotted vertical "
       "line marks the mean, 82,138 tries.")

STEP = 500


@figure("c9-hmsg-birthday", size=(4.4, 2.4), aspect="auto", alt=ALT)
def birthday(c):
    c.axes(0, 262_000, 0, 1.1, xlabel="n", ylabel="", xticks=(50_000, 100_000, 150_000, 200_000, 250_000),
           yticks=(0.5, 1), zero="0", over=0.0)
    c.segment((0, 1), (262_000, 1), color="muted", width=style.CTRL, dash="dashed")
    c.path([(n, n * (n - 1) / (2 * N)) for n in range(0, 92_501, STEP)] + [(92_682.4, 1.0)], color="series2",
           width=style.VECTOR, dash="dashed")
    c.path([(n, 1 - Q[n]) for n in range(0, 250_001, STEP)], color="series1", width=style.CURVE)
    c.segment((round(MEAN), 0), (round(MEAN), 1.05), color="ink", width=style.CTRL, dash="dotted")
    c.label((round(MEAN), 1.05), r"\text{mean } 82\,138", pos="right", size="footnotesize")
    c.point((HALF, 0.5), r"77\,164", pos="right", color="ink", size="footnotesize")
    c.label((60_000, 0.85), r"\tfrac{n(n-1)}{2N}", pos="left", color="series2", size="footnotesize")
