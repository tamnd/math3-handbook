"""N5, Chapter 12, fig:gz-opening.

The modulus |zeta(1/2 + it)| for 0 <= t <= 40. It is 1.4604 at t = 0, its largest value on the interval is about
2.94 near t = 35.4, and it vanishes at six points, 14.1347, 21.0220, 25.0109, 30.4249, 32.9351 and 37.5862.

The method: the program computes zeta by the alternating series with Borwein's weights (n = 60) and Gamma by the
Lanczos series, finds the sign changes of the Hardy function Z(t) on a grid of step 0.05, refines them by bisection,
and checks the six zeros and the values quoted.
"""

import cmath
import math

from mhb.figlib import FULL, figure

P = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059,
     12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7]


def cgamma(z):
    if z.real < 0.5:
        return math.pi / (cmath.sin(math.pi * z) * cgamma(1 - z))
    z -= 1
    x = P[0] + sum(P[i] / (z + i) for i in range(1, 9))
    t = z + 7.5
    return math.sqrt(2 * math.pi) * t ** (z + 0.5) * cmath.exp(-t) * x


N = 60
D = []
_s, _term = 0.0, 1.0
for _i in range(N + 1):
    if _i:
        _term *= (N + _i - 1) * 4 * (N - _i + 1) / ((2 * _i) * (2 * _i - 1))
    _s += _term
    D.append(_s)


def zeta(s):
    eta = sum((-1) ** k * (D[N] - D[k]) / D[N] * (k + 1) ** (-s) for k in range(N))
    return eta / (1 - 2 ** (1 - s))


def hardy(t):
    g = cgamma(complex(0.25, t / 2))
    v = g / abs(g) * cmath.exp(complex(0, -t / 2 * math.log(math.pi))) * zeta(complex(0.5, t))
    assert abs(v.imag) < 1e-9
    return v.real


ZEROS = []
a, fa = 0.0, hardy(0.0)
for k in range(1, 801):
    b = k * 0.05
    fb = hardy(b)
    if fa * fb < 0:
        lo, hi, flo = a, b, fa
        for _ in range(40):
            m = (lo + hi) / 2
            fm = hardy(m)
            if flo * fm <= 0:
                hi = m
            else:
                lo, flo = m, fm
        ZEROS.append((lo + hi) / 2)
    a, fa = b, fb
assert [round(z, 4) for z in ZEROS] == [14.1347, 21.022, 25.0109, 30.4249, 32.9351, 37.5862]
for z in ZEROS:
    assert abs(zeta(complex(0.5, z))) < 1e-9
assert abs(abs(zeta(complex(0.5, 0))) - 1.4604) < 5e-5
CURVE = [(k * 0.05, abs(zeta(complex(0.5, k * 0.05)))) for k in range(801)]
TOP = max(CURVE, key=lambda p: p[1])
assert abs(TOP[0] - 35.4) < 0.1 and abs(TOP[1] - 2.94) < 0.01

ALT = ("A graph over the interval from 0 to 40 of a positive curve that starts at about 1.46, oscillates with peaks "
       "of different heights up to about 2.9, and touches the horizontal axis at six marked points; the first three "
       "are labelled 14.13, 21.02 and 25.01.")


@figure("n5-gz-opening", size=(FULL, 1.45), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 40, 0, 3.1, xlabel="t", ylabel=r"|\zeta(\tfrac12 + it)|", xticks=[10, 30, 40], yticks=[1, 2, 3])
    c.curve(CURVE, color="accent")
    for k, z in enumerate(ZEROS):
        c.point((z, 0), label=("14.13", "21.02", "25.01")[k] if k < 3 else None, pos="below")
