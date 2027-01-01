"""C13, Chapter 6, fig:gssc-regeneration. The split AR(1) chain of Section 6.4 with rho = 0.9, C = [-1, 1] and
eps = 2 Phi(-0.9/s) = 0.03895, s = sqrt(0.19), from X_0 = 3, with numpy's generator with the seed 65. A state in C
with the coin 1 moves to a draw from nu (rejection: a normal Z with |Z| > 0.9/s, then sign(Z)(s|Z| - 0.9)); with the
coin 0 it moves to a draw from the residual kernel (a draw from P(x, .) kept with the probability 1 - g/p); off C it
moves by P. The new coin is 1 with the probability eps if the new state is in C. The regeneration times are the
times k + 1 with Y_k = 1. Checked: the path starts at 3, the coin is 1 only in C, and there are between 2 and 20
regeneration times among the 300 steps (the mean is about 8)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

RHO = 0.9
S = math.sqrt(1 - RHO * RHO)
EPS = math.erfc(RHO / S / math.sqrt(2))
assert abs(EPS - 0.03895) < 5e-6
RNG = np.random.default_rng(65)


def dens(x, y):
    return math.exp(-(y - RHO * x) ** 2 / (2 * S * S)) / (S * math.sqrt(2 * math.pi))


def g(y):
    return dens(0, abs(y) + RHO)


def step(x, coin):
    if abs(x) <= 1 and coin:
        while True:
            z = RNG.standard_normal()
            if abs(z) > RHO / S:
                return math.copysign(S * abs(z) - RHO, z)
    while True:
        z = RHO * x + S * RNG.standard_normal()
        if abs(x) > 1 or RNG.random() < 1 - g(z) / dens(x, z):
            return z


T = 300
X, YC = [3.0], []
for n in range(T):
    YC.append(abs(X[-1]) <= 1 and RNG.random() < EPS)
    if n < T - 1:
        X.append(step(X[-1], YC[-1]))
REGEN = [k + 1 for k in range(T - 1) if YC[k]]
assert X[0] == 3.0 and all(abs(X[k]) <= 1 for k in range(T) if YC[k])
assert 2 <= len(REGEN) <= 20
YMAX = max(3.2, max(abs(v) for v in X) + 0.2)

ALT = (f"A jagged path over 300 steps that starts at 3 and soon moves into the shaded band from minus 1 to 1. "
       f"{len(REGEN)} thin vertical lines mark the regeneration times "
       f"{', '.join(str(t) for t in REGEN[:-1])} and {REGEN[-1]}. Many visits to the band have no line.")


@figure("c13-gssc-regeneration", size=(FULL, 2.2), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 3, -YMAX, YMAX, xlabel="n", ylabel="X_n", xticks=[0, 1, 2, 3], xticklabels=["0", "100", "200", "300"],
           yticks=[-3, -1, 0, 1, 3], origin=(0, -YMAX), over=0.25)
    c.region([(0, -1), (3, -1), (3, 1), (0, 1)], color="muted")
    for t in REGEN:
        c.segment((t / 100, -YMAX), (t / 100, YMAX), color="series2", width=style.CTRL)
    c.curve(np.c_[np.arange(T) / 100, X], color="series1", width=style.VECTOR)
