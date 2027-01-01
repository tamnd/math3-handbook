"""C13, Chapter 6, fig:gssc-cycles. 400 cycles of the split AR(1) chain with rho = 0.9 and C = [-1, 1] (the same
steps as in c13-gssc-regeneration.py), from X_0 = 0 with numpy's generator with the seed 66; the delay before the
first regeneration is dropped. Each dot is (L_k, Z_k) with L_k the length of the cycle and Z_k the sum of X_n^2
over it. The line through 0 has the slope pi(x^2) = 1. Checked: 400 cycles; the mean length lies within four
standard errors of 1/(eps pi(C)) = 37.61; the ratio sum Z / sum L lies within four of its standard errors of 1."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

RHO = 0.9
S = math.sqrt(1 - RHO * RHO)
EPS = math.erfc(RHO / S / math.sqrt(2))
PIC = math.erf(1 / math.sqrt(2))
RNG = np.random.default_rng(66)


def dens(x, y):
    return math.exp(-(y - RHO * x) ** 2 / (2 * S * S)) / (S * math.sqrt(2 * math.pi))


def step(x, coin):
    if abs(x) <= 1 and coin:
        while True:
            z = RNG.standard_normal()
            if abs(z) > RHO / S:
                return math.copysign(S * abs(z) - RHO, z)
    while True:
        z = RHO * x + S * RNG.standard_normal()
        if abs(x) > 1 or RNG.random() < 1 - dens(0, abs(z) + RHO) / dens(x, z):
            return z


K = 400
L, Z = [], []
x, started, ln, sm = 0.0, False, 0, 0.0
while len(L) < K:
    coin = abs(x) <= 1 and RNG.random() < EPS
    if started:
        ln, sm = ln + 1, sm + x * x
    if coin:
        if started:
            L.append(ln)
            Z.append(sm)
        started, ln, sm = True, 0, 0.0
    x = step(x, coin)
L, Z = np.array(L, float), np.array(Z)
M = 1 / (EPS * PIC)
assert len(L) == K and abs(L.mean() - M) < 4 * L.std(ddof=1) / math.sqrt(K)
TH = Z.sum() / L.sum()
SE = math.sqrt(((Z - TH * L) ** 2).sum()) / L.sum()
assert abs(TH - 1) < 4 * SE
LMAX = float(math.ceil(L.max() / 50) * 50)
ZMAX = float(math.ceil(Z.max() / 50) * 50)

ALT = (f"A cloud of {K} dots with the cycle length from 1 to {int(L.max())} across and the cycle sum from 0 to "
       f"about {int(Z.max())} up. Most dots lie near the origin; the cloud spreads along a straight line of slope "
       f"1 through the origin.")


@figure("c13-gssc-cycles", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, LMAX, 0, ZMAX, xlabel="L_k", ylabel="Z_k", origin=(0, 0), over=0.04 * LMAX)
    top = min(LMAX, ZMAX)
    c.segment((0, 0), (top, top), color="muted", width=style.CTRL, dash="dashed")
    c.scatter(np.c_[L, Z], color="series1", r=1.3)
