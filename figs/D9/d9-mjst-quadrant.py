"""D9, Chapter 10, fig:mjst-quadrant. The event of Lambda_rho(a, b) for rho = 1/2: the quadrant u <= s, v <= t with
s = t = Phi^{-1}(a), shaded, with three ellipses on which the bivariate normal density is constant. Panel (a) has
a = 1/2 (s = 0, probability 1/3). Panel (b) has a = 1/10 (s = -1.28155, probability 0.03240).

The program checks the two probabilities: 1/3 by Sheppard's formula, and 0.03240 by the integral
int_{-inf}^s phi(x) Phi((s - rho x)/sqrt(1 - rho^2)) dx with Simpson's rule, against a sample of 400000 pairs with a
fixed seed.
"""

import math
import random

from mhb.figlib import figure, style

RHO = 0.5
SIG = math.sqrt(1 - RHO ** 2)


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def inv(p):
    lo, hi = -10.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if Phi(mid) < p else (lo, mid)
    return (lo + hi) / 2


def quadrant(s, t):
    n, lo = 4000, -12.0
    h = (s - lo) / n
    tot = 0.0
    for k in range(n + 1):
        x = lo + k * h
        w = 1 if k in (0, n) else (4 if k % 2 else 2)
        tot += w * phi(x) * Phi((t - RHO * x) / SIG)
    return tot * h / 3


S1 = inv(0.1)
assert abs(S1 + 1.28155) < 1e-5
P0, P1 = quadrant(0, 0), quadrant(S1, S1)
assert abs(P0 - 1 / 3) < 1e-9 and abs(P0 - (0.25 + math.asin(RHO) / (2 * math.pi))) < 1e-9
assert abs(P1 - 0.032402) < 5e-7
rng = random.Random(10)
hits = 0
for _ in range(400000):
    z1, z2 = rng.gauss(0, 1), rng.gauss(0, 1)
    hits += z1 <= S1 and RHO * z1 + SIG * z2 <= S1
assert abs(hits / 400000 - P1) < 0.001

L = 2.7
RADII = (0.7, 1.4, 2.1)


def ellipse(r):
    # the level set u^2 - 2 rho u v + v^2 = r^2 (1 - rho^2), as the image of a circle of radius r
    return [(r * math.cos(k / 60 * math.pi), RHO * r * math.cos(k / 60 * math.pi) + SIG * r * math.sin(k / 60 * math.pi))
            for k in range(121)]


ALT = ("Two panels with axes u and v. In each, three nested ellipses centred at the origin are tilted along the "
       "diagonal. Left: the lower left quarter of the plane is shaded and carries the label one third. Right: a "
       "smaller quadrant with its corner at u = v = -1.28 is shaded; only a small piece of the outer ellipse "
       "enters it, and it carries the label 0.0324.")


@figure("d9-mjst-quadrant", size=(5.0, 2.45), panels=2, alt=ALT)
def draw(a, b):
    for c, s, lab in ((a, 0.0, r"\tfrac{1}{3}"), (b, S1, "0.0324")):
        c.axes(-L, L, -L, L, xlabel="u", ylabel="v", xticks=[], yticks=[], over=0.1)
        c.region([(-L, s), (s, s), (s, -L), (-L, -L)], color="series2", k=0.75)
        for r in RADII:
            c.curve(ellipse(r), color="series1", width=style.CTRL)
        c.label((-2.1, -2.4) if s else (-2.2, -2.2), lab, pos="center", size="footnotesize", halo=True)
