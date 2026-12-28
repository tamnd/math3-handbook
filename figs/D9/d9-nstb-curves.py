"""D9, Chapter 4, fig:nstb-curves. Stab_rho[f] = sum_k rho^k W^k[f] on [-1, 1] for the dictator, the parity of three
bits, Maj_3 and Maj_9, and the limit (2/pi) arcsin rho of the majorities.

The program computes the weights of the majorities by the fast transform, checks the values at rho = 1/2 (13/32
and 2979769/8388608 for Maj_3 and Maj_9), checks that every curve is odd and is at least 0 for rho >= 0, so the
legend in the lower right corner meets no curve, and that Maj_9 stays within 0.03 of the limit for |rho| <= 0.6 and within 0.1 on [-1, 1].
"""

import math
from fractions import Fraction
from itertools import product

from mhb.figlib import figure, style


def weights(n, f):
    pts = list(product([1, -1], repeat=n))
    w = [Fraction(0)] * (n + 1)
    for s in product([0, 1], repeat=n):
        c = Fraction(sum(f(x) * math.prod(x[i] for i in range(n) if s[i]) for x in pts), 2 ** n)
        w[sum(s)] += c * c
    return w


def maj(x):
    return 1 if sum(x) > 0 else -1


W3, W9 = weights(3, maj), weights(9, maj)
assert W3 == [0, Fraction(3, 4), 0, Fraction(1, 4)]


def stab(w):
    return lambda r: sum(float(wk) * r ** k for k, wk in enumerate(w))


assert sum(wk * Fraction(1, 2) ** k for k, wk in enumerate(W3)) == Fraction(13, 32)
assert sum(wk * Fraction(1, 2) ** k for k, wk in enumerate(W9)) == Fraction(2979769, 8388608)
CURVES = [("dictator", lambda r: r, "ink", "solid"), ("parity", lambda r: r ** 3, "series4", "solid"),
          ("Maj3", stab(W3), "series1", "solid"), ("Maj9", stab(W9), "series2", "solid"),
          ("limit", lambda r: 2 / math.pi * math.asin(r), "muted", "dashed")]
GRID = [i / 200 for i in range(-200, 201)]
for _, f, _, _ in CURVES:
    assert all(abs(f(-r) + f(r)) < 1e-12 for r in GRID)
    assert all(f(r) >= 0 for r in GRID if r >= 0)
assert max(abs(stab(W9)(r) - 2 / math.pi * math.asin(r)) for r in GRID if abs(r) <= 0.6) < 0.03
assert max(abs(stab(W9)(r) - 2 / math.pi * math.asin(r)) for r in GRID) < 0.1

LEG = [(r"x_1", "ink", "solid"), (r"\chi_{[3]}", "series4", "solid"), (r"\mathrm{Maj}_3", "series1", "solid"),
       (r"\mathrm{Maj}_9", "series2", "solid"), (r"\tfrac{2}{\pi}\arcsin\rho", "muted", "dashed")]

ALT = ("A plot of noise stability against rho from -1 to 1, with five odd curves through the origin and the points "
       "(-1, -1) and (1, 1). The dictator is the straight diagonal. The parity of three bits is the flat cubic. "
       "The majorities of 3 and of 9 lie between them, and the curve of the majority of 9 lies close to a dashed "
       "arcsine curve, which is steep at the ends. A legend in the lower right names the five curves.")


@figure("d9-nstb-curves", size=(3.6, 3.0), aspect="auto", alt=ALT)
def curves(c):
    c.axes(-1, 1, -1, 1, xlabel=r"\rho", ylabel=r"\operatorname{Stab}_\rho", xticks=[-1, 0.5, 1],
           yticks=[-1, -0.5, 0.5, 1], over=0.2, zero="")
    for _, f, col, dash in CURVES:
        c.curve([(r, f(r)) for r in GRID], color=col, width=style.CURVE, dash=dash)
    for j, (name, col, dash) in enumerate(LEG):
        y = -0.3 - 0.15 * j
        c.segment((0.38, y), (0.53, y), color=col, width=style.CURVE, dash=dash)
        c.label((0.56, y), name, pos="right", size="footnotesize", gap=1.0)
