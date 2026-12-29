"""D9, Chapter 10, fig:mjst-table. The noise stability Stab_rho of balanced functions on 15 bits, for 0 <= rho <= 0.6:
the dictator x_1, the halfspace sgn(5 x_1 + x_2 + ... + x_15) and the majority of 15 bits. The cycle of majorities of
the table runs within 0.026 of the majority and is left out. The dashed curve is (2/pi) arcsin(rho), the limit for the majority and the
main term of Section 10.5 for the mean 1/2.

The program computes the Fourier weights W^k by the fast Walsh-Hadamard transform, checks the values at rho = 1/2
and the largest influences of the table of Section 10.1 (the same numbers as examples/D9/stablest), and checks that
Stab_rho = sum_k rho^k W^k is 1 at rho = 1.
"""

import math
from fractions import Fraction

import numpy as np

from mhb.figlib import figure

N = 15
X = np.arange(1 << N)
BITS = 1 - 2 * ((X[:, None] >> np.arange(N)) & 1)          # row x: the signs x_1, ..., x_15
SIZE = ((X[:, None] >> np.arange(N)) & 1).sum(axis=1)     # |S| for the set S with the indicator x


def sgn(v):
    assert not np.any(v == 0)
    return np.where(v > 0, 1, -1)


def weights(f):
    """W^0, ..., W^15 of f with values 1 and -1, and its largest influence as a fraction."""
    a = f.astype(np.int64).copy()
    h = 1
    while h < len(a):
        a = a.reshape(-1, 2, h)
        a = np.stack([a[:, 0] + a[:, 1], a[:, 0] - a[:, 1]], axis=1).reshape(-1)
        h *= 2
    c2 = (a.astype(float) / len(a)) ** 2
    w = np.bincount(SIZE, weights=c2, minlength=N + 1)
    inf = max(Fraction(int(np.count_nonzero(f != f[X ^ (1 << i)])), 1 << N) for i in range(N))
    return w, inf


FUNCS = {
    "dictator": BITS[:, 0],
    "w5": sgn(5 * BITS[:, 0] + BITS[:, 1:].sum(axis=1)),
    "w9": sgn(9 * BITS[:, 0] + BITS[:, 1:].sum(axis=1)),
    "w13": sgn(13 * BITS[:, 0] + BITS[:, 1:].sum(axis=1)),
    "cycle": sgn(sum(sgn(BITS[:, i] + BITS[:, (i + 1) % N] + BITS[:, (i + 2) % N]) for i in range(N))),
    "maj": sgn(BITS.sum(axis=1)),
}
WANT = {"dictator": (0.500000, Fraction(1)), "w13": (0.499881, Fraction(8191, 8192)),
        "w9": (0.489262, Fraction(4043, 4096)), "w5": (0.405956, Fraction(6721, 8192)),
        "cycle": (0.322350, Fraction(1641, 8192)), "maj": (0.346046, Fraction(429, 2048))}
W = {}
for name, f in FUNCS.items():
    w, inf = weights(f)
    W[name] = w
    s = sum(w[k] * 0.5 ** k for k in range(N + 1))
    assert abs(s - WANT[name][0]) < 5e-7 and inf == WANT[name][1], (name, s, inf)
    assert abs(w.sum() - 1) < 1e-12 and w[0] < 1e-20


def stab(name, r):
    return sum(W[name][k] * r ** k for k in range(N + 1))


RMAX = 0.6
RS = [RMAX * k / 120 for k in range(121)]
SHOWN = {"dictator": ("series1", r"x_1"), "w5": ("series2", r"w = 5"), "maj": ("series3", r"\mathrm{Maj}_{15}")}
CURVES = {name: [(r, stab(name, r)) for r in RS] for name in SHOWN}
ARC = [(r, 2 / math.pi * math.asin(r)) for r in RS]
END = {name: stab(name, RMAX) for name in SHOWN}
# the labels sit at the right ends of the curves, far enough apart
assert END["dictator"] - END["w5"] > 0.06 and END["w5"] - END["maj"] > 0.06
assert max(abs(stab("cycle", r) - stab("maj", r)) for r in RS) < 0.026

ALT = ("Axes rho from 0 to 0.6 and Stab from 0 to 0.6. Three solid curves rise from 0 at rho = 0: the straight line "
       "of the dictator on top, the halfspace with one heavy weight below it, and the majority of 15 at the bottom. "
       "A dashed curve, two over pi times arcsin rho, runs just below the majority. A dotted vertical guide marks "
       "rho = 1/2.")


@figure("d9-mjst-table", size=(3.6, 2.6), alt=ALT)
def draw(c):
    c.axes(0, RMAX, 0, RMAX, xlabel=r"\rho", ylabel=r"\mathrm{Stab}_\rho", xticks=[0, 0.25, 0.5],
           yticks=[0.25, 0.5], origin=(0, 0), zero="", over=0.04)
    c.segment((0.5, 0), (0.5, RMAX), color="muted", dash="dotted")
    c.curve(ARC, color="muted", dash="dashed")
    for name, (col, words) in SHOWN.items():
        c.curve(CURVES[name], color=col)
        c.label((RMAX, END[name]), words, pos="right")
