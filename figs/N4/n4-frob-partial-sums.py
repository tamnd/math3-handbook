"""N4, Chapter 6, fig:frob-partial-sums. Partial sums of the series of Ai against Ai from rk4.

The coefficients come from the recurrence (k + 2)(k + 1) a_{k+2} = a_{k-1} of alg:frob-recurrence with
a_0 = Ai(0) = 0.355028053887817 and a_1 = Ai'(0) = -0.258819403792807. The program checks that the series with 80
terms agrees with rk4 (4000 steps each way) on [-8, 3] to 1e-8, and finds the point where each partial sum first
differs from Ai by more than 0.02 on the left: about -1.75, -2.84 and -4.48 for the degrees 6, 12 and 24.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style
from n4kit import rk4

A0, A1 = 0.355028053887817, -0.258819403792807


def coeffs(n):
    a = [0.0] * n
    a[0], a[1] = A0, A1
    for k in range(0, n - 2):
        a[k + 2] = (a[k - 1] if k >= 1 else 0.0) / ((k + 2) * (k + 1))
    return a


def psum(a, deg, t):
    return sum(a[k] * t ** k for k in range(deg + 1))


def f(t, x):
    return np.array([x[1], t * x[0]])


TP, XP = rk4(f, [A0, A1], 0.0, 3.0, 4000)
TM, XM = rk4(f, [A0, A1], 0.0, -8.0, 4000)
TS = np.concatenate([TM[::-1], TP[1:]])
AI = np.concatenate([XM[::-1, 0], XP[1:, 0]])
A = coeffs(80)
assert np.max(np.abs(np.array([psum(A, 79, t) for t in TS]) - AI)) < 1e-8
assert abs(np.interp(1.0, TS, AI) - 0.135292416312881) < 1e-7


def leave(deg):
    for t, y in zip(TM, XM[:, 0]):
        if abs(psum(A, deg, t) - y) > 0.02:
            return float(t)
    return -8.0


L6, L12, L24 = leave(6), leave(12), leave(24)
assert abs(L6 + 1.75) < 0.02 and abs(L12 + 2.84) < 0.02 and abs(L24 + 4.48) < 0.02, (L6, L12, L24)

ALT = ("Over t from minus 8 to 3, a solid curve that oscillates with small amplitude for negative t and decays to 0 "
       "for positive t. Three polynomial curves agree with it near 0 and leave it on the left, the first near "
       "t = -1.7, the second near t = -2.8 and the third near t = -4.5, where each shoots off up or down.")
H_IN = 2.3
LO, HI = -0.75, 0.85


def pieces(deg, start):
    out, cur = [], []
    for t in np.linspace(start, 3.0, 1101):
        y = psum(A, deg, float(t))
        if LO <= y <= HI:
            cur.append((float(t), float(y)))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


@figure("n4-frob-partial-sums", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def partial_sums(c):
    c.view(-8.6, 3.6, -0.85, 0.95)
    c.axes(-8, 3, -0.75, 0.85, xlabel="t", ylabel="y", xticks=[-8, -6, -4, -2, 2], yticks=[-0.5, 0.5], halo=True)
    for deg, start, col, dash, w in ((6, L6 - 0.8, "muted", "solid", style.CTRL),
                                     (12, L12 - 0.8, "ink", "dotted", style.VECTOR),
                                     (24, L24 - 0.8, "series2", "dashed", style.VECTOR)):
        for p in pieces(deg, start):
            c.path(p, color=col, width=w, dash=dash)
    c.path([(float(t), float(y)) for t, y in zip(TS[::8], AI[::8])], color="series1", width=style.CURVE)
    c.label((-2.45, -0.36), "6", pos="below", color="muted", size="footnotesize")
    c.label((-3.85, -0.68), "12", pos="left", color="ink", size="footnotesize")
    c.label((-5.3, -0.68), "24", pos="left", color="series2", size="footnotesize")
