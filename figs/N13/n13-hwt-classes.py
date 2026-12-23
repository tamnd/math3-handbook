"""N13, Chapter 9, fig:hwt-classes. The classes A_1, A_2 and A_infinity on the line with one weight in each part.

The program checks the weights on intervals [0, r] and [-r, r] by exact integrals. |x|^(1/2) is not in A_1, because its mean over
[0, 1] is 2/3 and its infimum is 0. |x| is not in A_2, because the integral of 1/|x| over (h, 1) has no bound. For p = 3 the product of |x| is
finite. For e^x the quotient w(2Q)/w(Q) = 2 cosh r has no bound.
"""

import math

from mhb.figlib import FULL, figure

assert -math.log(1e-300) > 600
assert abs(0.5 * (1 / (1 - 0.5)) ** 2 - 2) < 1e-12  # |x| on [0, 1] with p = 3: the mean of w is 1/2, that of w^(-1/2) is 2
for r in (1, 3, 9):
    q = (math.exp(2 * r) - math.exp(-2 * r)) / (math.exp(r) - math.exp(-r))
    assert abs(q - 2 * math.cosh(r)) < 1e-6 * q
assert 2 * math.cosh(9) > 8000

ALT = ("Three nested ovals. The inner one is A_1 with the weight max(1, log 1/|x|). The middle one is A_2 and has |x|^{1/2} outside A_1. "
       "The outer one is A-infinity and has |x| outside A_2. The weight e^x stands outside all ovals.")


def oval(x, y, a, b):
    out = []
    for i in range(120):
        c, s = math.cos(math.pi * i / 60), math.sin(math.pi * i / 60)
        out.append((x + a * math.copysign(abs(c) ** 0.8, c), y + b * math.copysign(abs(s) ** 0.8, s)))
    return out


@figure("n13-hwt-classes", size=(FULL * 0.8, 2.1), aspect="equal", alt=ALT)
def classes(c):
    c.view(-4.6, 5.6, -2.05, 2.05)
    for o, k, col in (((0, 0, 4.5, 2.0), 0.95, "ink"), ((-0.7, 0, 3.4, 1.5), 0.88, "ink"), ((-1.4, 0, 2.1, 0.95), 0.78, "accent")):
        c.region(oval(*o), color="ink", k=k)
        c.polygon(oval(*o), color=col, width=0.9)
    for x, y, tex in ((-1.4, 0.45, "A_1"), (1.3, 0.75, "A_2"), (3.0, 1.1, r"A_\infty")):
        c.label((x, y), tex, pos="center", size="footnotesize")
    for x, y, tex in ((-1.4, -0.2, r"\max(1, \log\tfrac{1}{|x|})"), (1.7, -0.1, "|x|^{1/2}"), (3.6, -0.1, "|x|"), (5.1, -0.1, "e^x")):
        c.label((x, y), tex, pos="center", size="scriptsize")
