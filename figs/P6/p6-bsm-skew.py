"""P6, Chapter 11, fig:bsm-skew. Implied volatility of a local volatility model.

The call prices at the maturity 1 of dS = 0.05 S dt + sigma(S) S dW with sigma(x) = 0.2 sqrt(100/x) and S_0 = 100,
from the forward equation of Dupire solved as in Dupire of examples/P6/blackscholes (the strikes from 0 to 300 with 600
cells, 10000 explicit time steps), and their implied volatilities by bisection, against the strike from 60 to 150
(solid, with dots every 10). The local volatility sigma(K) is dashed. The program checks the table of Section 11.7.
"""

import math

import numpy as np
from mhb.figlib import WIDE, figure

from _bsm import R, call

KMAX, M, STEPS = 300.0, 600, 10000


def local(x):
    return 0.2 * np.sqrt(100 / x)


def dupire():
    dk, dt = KMAX / M, 1.0 / STEPS
    k = np.arange(M + 1) * dk
    c = np.maximum(100 - k, 0)
    a = np.zeros(M + 1)
    a[1:] = (local(k[1:]) * k[1:]) ** 2 / 2
    for _ in range(STEPS):
        second = (c[2:] - 2 * c[1:-1] + c[:-2]) / dk ** 2
        first = (c[2:] - c[:-2]) / (2 * dk)
        c[1:-1] = c[1:-1] + dt * (a[1:-1] * second - R * k[1:-1] * first)
        c[0], c[-1] = 100.0, 0.0
    return k, c


def implied(p, k):
    lo, hi = 1e-4, 2.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if call(100.0, k, 1.0, R, mid) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


STRIKES, CALLS = dupire()
SHOW = [(float(k), implied(float(c), float(k))) for k, c in zip(STRIKES, CALLS) if 60 <= k <= 150]
TABLE = {60: (42.9632, 0.2266), 80: (24.7523, 0.2114), 100: (10.4534, 0.2001), 120: (2.9481, 0.1911),
         140: (0.5412, 0.1838), 150: (0.1984, 0.1806)}
for k, (price, vol) in TABLE.items():
    j = int(round(k * M / KMAX))
    assert abs(CALLS[j] - price) < 5e-4 and abs(implied(float(CALLS[j]), float(k)) - vol) < 5e-4
assert all(x[1] > y[1] for x, y in zip(SHOW, SHOW[1:])) and abs(math.sqrt(100 / 60) * 0.2 - 0.2582) < 5e-5

ALT = ("A plot over the strike from 60 to 150 with two falling curves. The solid curve with dots falls gently from "
       "about 0.227 to about 0.181. The dashed curve is steeper: it starts higher, near 0.258, crosses the solid one "
       "at the strike 100 near 0.2, and ends lower, near 0.163.")


@figure("p6-bsm-skew", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def skew(c):
    c.axes(60, 156, 0.15, 0.265, xlabel="K", ylabel="", xticks=[60, 80, 100, 120, 140], yticks=[0.16, 0.2, 0.24],
           over=0.008, origin=(60, 0.15), zero="")
    c.curve([(round(k, 2), round(v, 5)) for k, v in SHOW], color="series1", width=1.0)
    c.scatter([(k, round(v, 5)) for k, v in SHOW if abs(k % 10) < 1e-9], color="series1", r=1.6)
    grid = np.linspace(60, 150, 181)
    c.curve([(round(float(k), 2), round(float(local(k)), 5)) for k in grid], color="series2", width=1.0,
            dash="dashed")
