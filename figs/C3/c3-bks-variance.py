"""C3, Chapter 2, fig:bks-variance. The error of three algorithms for the variance as the data move away from 0.

The data are x_i = c + z_i for i = 1 to 1000, where the z_i are uniform in [0, 1) from random.Random(1), and c runs
over 10^(k/4) for k = 0 to 36. For each c the program computes the variance by one pass, by two passes and by
Welford's update, with the Python copies of fpa.OnePass, fpa.TwoPass and fpa.Welford, and compares each with the
exact variance of the stored data in rational arithmetic. It computes the condition number
kappa = sqrt(1 + n m^2 / ((n - 1) s^2)) of the variance of Chan, Golub and LeVeque. It checks that the error of one
pass stays between 0.5 kappa^2 u and 100 kappa^2 u, that the error of Welford's update stays below 2 kappa u, that the error of two
passes stays below 100 u up to c = 10^7, and that one pass returns no correct digit from c = 10^7 on."""

import math
import random
from fractions import Fraction

from _c3 import U, logaxes, one_pass, two_pass, welford
from mhb.figlib import WIDE, figure

rng = random.Random(1)
Z = [rng.random() for _ in range(1000)]
KS = list(range(0, 37))
C, KAP, E1, E2, EW = [], [], [], [], []
for k in KS:
    c = 10 ** (k / 4)
    x = [c + t for t in Z]
    f = [Fraction(v) for v in x]
    m = sum(f) / len(f)
    v = sum((t - m) ** 2 for t in f) / (len(f) - 1)
    C.append(c)
    KAP.append(math.sqrt(float(1 + len(x) * m * m / ((len(x) - 1) * v))))
    E1.append(float(abs(Fraction(one_pass(x)) - v) / v))
    E2.append(float(abs(Fraction(two_pass(x)) - v) / v))
    EW.append(float(abs(Fraction(welford(x)) - v) / v))
for c, kap, e1, e2, ew in zip(C, KAP, E1, E2, EW):
    assert 0.5 * kap * kap * U < e1 < 100 * kap * kap * U, (c, e1 / (kap * kap * U))
    assert ew < 2 * kap * U, (c, ew / (kap * U))
    assert c > 1e7 * 1.01 or e2 < 100 * U, (c, e2 / U)
    assert c < 1e7 * 0.99 or e1 > 1, (c, e1)
assert all(e > 0 for e in E2 + EW)
FLOOR = -17

ALT = ("A plot on scales of powers of ten of the relative error of the computed variance against the shift c from 1 "
       "to 10^9. The errors of the one-pass formula (accent dots) rise along the dashed line kappa squared times u "
       "from about 10^-13 to above 10^4. The errors of Welford's update (grey circles) rise along the dotted line "
       "kappa times u to about 10^-7. The errors of the two-pass formula (black squares) stay near 10^-15 up to c = "
       "10^7 and then grow to about 10^-11.")


def L(v):
    return max(math.log10(v), FLOOR)


@figure("c3-bks-variance", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def variance(c):
    logaxes(c, 0, 9.2, FLOOR, 5, xlabel="c", ylabel="error", xticks=[0, 3, 6, 9], yticks=[-15, -10, -5, 0, 5])
    lc = [math.log10(v) for v in C]
    c.curve([(x, math.log10(k * k * U)) for x, k in zip(lc, KAP)], color="accent", width=0.6, dash="dashed")
    c.curve([(x, math.log10(k * U)) for x, k in zip(lc, KAP)], color="muted", width=0.6, dash="dotted")
    for x, e1, e2, ew in zip(lc, E1, E2, EW):
        c.point((x, L(e1)), r=1.6, color="accent")
        c.point((x, L(ew)), r=1.9, color="muted", hollow=True)
        c.polygon([(x - 0.06, L(e2) - 0.35), (x + 0.06, L(e2) - 0.35), (x + 0.06, L(e2) + 0.35),
                   (x - 0.06, L(e2) + 0.35)], fill="ink", color="ink", width=0.3)
    c.label((7.0, math.log10(KAP[28] ** 2 * U)), r"\kappa^2 u", pos="below right", size="footnotesize",
            color="accent", gap=4)
    c.label((7.5, math.log10(KAP[30] * U)), r"\kappa u", pos="above left", size="footnotesize", gap=4)
    c.text((2.3, -3.0), "one pass", pos="right", size="footnotesize", color="accent")
    c.text((5.1, -12.3), "Welford", pos="right", size="footnotesize")
    c.text((7.4, -10.3), "two passes", pos="right", size="footnotesize")
