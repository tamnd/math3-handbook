"""D9, Chapter 6, fig:hypc-levels. The weight W^1[1_A] for the Hamming balls A = {x : x_1 + ... + x_101 >= t},
t = 1, 5, ..., 41, against alpha = mu(A), on logarithmic scales, with the curves 2e alpha^2 ln(1/alpha) (dashed,
the level-k inequality for k = 1) and 2 alpha^2 ln(1/alpha) (solid).

All values are exact sums of binomial coefficients. For odd t, hat 1_A(i) = Pr[S_100 = t - 1]/2, where S_100 is
the sum of 100 uniform signs, so W^1[1_A] = (101/4) Pr[S_100 = t - 1]^2. The program checks that every dot lies
below the solid curve, that the ratio to the solid curve grows with t, and the numbers quoted for t = 21 and t = 1.
"""

import math

from mhb.figlib import figure, style

N = 101
TS = list(range(1, 42, 4))


def alpha(t):
    return sum(math.comb(N, k) for k in range((N + t + 1) // 2, N + 1)) / 2 ** N


def weight(t):
    p = math.comb(N - 1, (N - 1 + t - 1) // 2) / 2 ** (N - 1)
    return N * p * p / 4


def sharp(a):
    return 2 * a * a * math.log(1 / a)


DOTS = [(alpha(t), weight(t)) for t in TS]
ratios = [w / sharp(a) for a, w in DOTS]
assert all(r < 1 for r in ratios) and ratios == sorted(ratios)
assert abs(alpha(1) - 0.5) < 1e-15 and abs(weight(1) - 0.160) < 0.0005
a21, w21 = alpha(21), weight(21)
assert abs(a21 - 0.0230) < 0.00005 and abs(w21 - 0.00297) < 0.000005
assert abs(math.e * sharp(a21) - 0.0109) < 0.00005 and abs(sharp(a21) - 0.00400) < 0.000005
assert min(a for a, _ in DOTS) > 2e-5 and min(w for _, w in DOTS) > 1e-8 and sharp(2e-5) > 10 ** -8.5

LO, HI = math.log10(2e-5), math.log10(0.5)
GRID = [10 ** (LO + (HI - LO) * i / 300) for i in range(301)]
TICKX = [-5, -4, -3, -2, -1, 0]
TICKY = [-8, -6, -4, -2, 0]

ALT = ("Eleven dots and two curves on logarithmic scales. The horizontal axis is alpha from 10 to the -5 up to 1, "
       "the vertical axis is the level-1 weight from 10 to the -8 up to 1. The dots, for Hamming balls of 101 bits, "
       "fall from the upper right to the lower left. The dashed curve lies above the solid curve, and all dots lie "
       "below the solid curve, closer to it at the lower left.")


@figure("d9-hypc-levels", size=(3.8, 2.6), aspect="auto", alt=ALT)
def levels(c):
    c.axes(-5, 0, -8.5, 0, xlabel=r"\alpha", ylabel=r"W^1[1_A]", xticks=TICKX, yticks=TICKY,
           xticklabels=["10^{%d}" % k if k else "1" for k in TICKX],
           yticklabels=["10^{%d}" % k if k else "1" for k in TICKY], over=0.3, origin=(-5, -8.5), zero="")
    c.curve([(math.log10(a), math.log10(math.e * sharp(a))) for a in GRID], color="series2", width=style.CURVE,
            dash="dashed")
    c.curve([(math.log10(a), math.log10(sharp(a))) for a in GRID], color="series1", width=style.CURVE)
    for a, w in DOTS:
        c.point((math.log10(a), math.log10(w)))
    c.label((-2.6, math.log10(math.e * sharp(10 ** -2.6)) + 0.3), r"2e\,\alpha^2 \ln(1/\alpha)", pos="above left",
            size="footnotesize", halo=True)
