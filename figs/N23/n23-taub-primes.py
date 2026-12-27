"""N23, Chapter 4, fig:taub-primes. The quotients psi(x)/x and pi(x) ln x / x for 10 <= x <= 10^6.

A sieve up to 10^6 gives the primes. psi(x) is the sum of ln p over the prime powers p^k <= x, and pi(x) is the number
of primes up to x. The program checks the values at 10^6 that the caption names: 0.9996 and 1.0845. The horizontal
scale is log_10 x. The graphs go through 480 points with equal steps on this scale.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 10 ** 6
_sieve = np.ones(N + 1, dtype=bool)
_sieve[:2] = False
for _d in range(2, 1001):
    if _sieve[_d]:
        _sieve[_d * _d::_d] = False
PRIMES = np.nonzero(_sieve)[0]
_steps = np.zeros(N + 1)
for _p in PRIMES:
    if _p > 1000:
        break
    _q = int(_p) * int(_p)
    while _q <= N:
        _steps[_q] += math.log(_p)
        _q *= int(_p)
_steps[PRIMES] += np.log(PRIMES)
PSI, PI = np.cumsum(_steps), np.cumsum(_sieve)

assert PI[N] == 78498 and abs(PSI[N] / N - 0.9996) < 5e-5 and abs(PI[N] * math.log(N) / N - 1.0845) < 5e-5

ALT = ("Two graphs over a logarithmic scale from 10 to a million. The dark one, for psi, moves up and down around the "
       "dashed line at height 1 and comes close to it from about 1000 on. The light one, for the number of primes, "
       "rises to about 1.25 near x = 100 and then falls slowly to 1.08 at a million.")


@figure("n23-taub-primes", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def primes(c):
    c.axes(1, 6.1, 0.6, 1.35, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5, 6],
           xticklabels=["10", "10^2", "10^3", "10^4", "10^5", "10^6"], yticks=[0.6, 0.8, 1, 1.2], over=0.08, zero="",
           origin=(1, 0.6))
    c.segment((1, 1), (6.1, 1), color="muted", width=0.8, dash="dashed")
    xs = [10 ** (1 + 5 * i / 480) for i in range(481)]
    light = [(math.log10(x), PI[min(int(x + 1e-6), N)] * math.log(x) / x) for x in xs]
    dark = [(math.log10(x), PSI[min(int(x + 1e-6), N)] / x) for x in xs]
    c.polyline(light, color="series2", width=0.9)
    c.polyline(dark, color="series1", width=0.9)
    c.label((4, 1.13), r"\pi(x) \ln x / x", pos="above", size="scriptsize", color="series2", gap=4)
    c.label((4, 0.99), r"\psi(x) / x", pos="below", size="scriptsize", color="series1", gap=6)
