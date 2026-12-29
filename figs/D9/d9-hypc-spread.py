"""D9, Chapter 6, fig:hypc-spread. The law of Q_12 = (66)^(-1/2) sum_{i<j} x_i x_j on the uniform cube.

With s = x_1 + ... + x_12, the sum of the products is (s^2 - 12)/2, so Q_12 takes seven values, one for each |s|.
The program checks the probabilities against a direct count over the 4096 points, checks that they add to 1,
that E[Q^2] = 1 and E[Q^4] = 368/33, and that the bars outside |t| < 1/2 carry 761/2048.
"""

import math
from fractions import Fraction
from itertools import product

from mhb.figlib import figure, style

N = 12
LAW = {}
for b in range(N + 1):
    s = N - 2 * b
    LAW[abs(s)] = LAW.get(abs(s), 0) + Fraction(math.comb(N, b), 2 ** N)
count = {}
for x in product([1, -1], repeat=N):
    s = sum(x)
    prods = sum(x[i] * x[j] for i in range(N) for j in range(i + 1, N))
    assert 2 * prods == s * s - N
    count[abs(s)] = count.get(abs(s), 0) + 1
assert all(Fraction(count[a], 2 ** N) == LAW[a] for a in LAW)
assert sum(LAW.values()) == 1
VAL = {a: Fraction(a * a - N, 2) for a in LAW}  # the sum of products; Q = VAL / sqrt(66)
assert sum(p * VAL[a] ** 2 for a, p in LAW.items()) == 66
assert sum(p * VAL[a] ** 4 for a, p in LAW.items()) / 66 ** 2 == Fraction(368, 33)
OUT = sum(p for a, p in LAW.items() if 4 * VAL[a] ** 2 >= 66)
assert OUT == Fraction(761, 2048)
BARS = sorted((float(VAL[a]) / math.sqrt(66), float(p)) for a, p in LAW.items())
assert abs(BARS[-1][0] - math.sqrt(66)) < 1e-12 and max(h for _, h in BARS) < 0.4

ALT = ("A bar chart of the law of the normed sum of the 66 products of pairs of 12 signs. Seven bars stand at "
       "the values -0.74, -0.49, 0.25, 1.48, 3.2, 5.4 and 8.1. The tallest bar, about 0.39, is at -0.49. A grey "
       "band covers the values between -1/2 and 1/2. The bar at -0.74 and the bars from 1.48 upward lie "
       "outside the band, and together they carry the probability 0.372.")


@figure("d9-hypc-spread", size=(3.8, 2.4), aspect="auto", alt=ALT)
def spread(c):
    c.region([(-0.5, 0), (0.5, 0), (0.5, 0.42), (-0.5, 0.42)], color="muted", k=style.REGION)
    c.axes(-1.4, 8.5, 0, 0.42, xlabel="t", ylabel=r"\Pr[Q_{12} = t]", xticks=[-1, 0, 1, 2, 4, 6, 8],
           yticks=[0.1, 0.2, 0.3, 0.4], over=0.3, origin=(-1.4, 0), zero="")
    w = 0.09
    for x, h in BARS:
        col = "series1" if abs(x) >= 0.5 else "muted"
        c.polygon([(x - w, 0), (x + w, 0), (x + w, h), (x - w, h)], fill=col, color=col, width=style.AXIS)
    c.label((5.4, 0.25), r"\Pr[|Q_{12}| \ge \tfrac12] = \tfrac{761}{2048}", pos="center", size="footnotesize")
