"""N4, Chapter 6, fig:frob-legendre. The Legendre polynomials P_0 to P_5 on [-1, 1].

The coefficients come from the recurrence eq:frob-legendre-recurrence in exact rational arithmetic, normalized by
P_n(1) = 1, as in the function Legendre of examples/N4/series. The program checks P_5 = (63 t^5 - 70 t^3 + 15 t)/8,
that P_n solves Legendre's equation exactly, that P_n has n simple zeros in (-1, 1) that alternate with those of
P_{n+1}, that |P_n| <= 1 on [-1, 1], and the integrals of P_m P_n against 0 and 2/(2n + 1), all in exact arithmetic.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import WIDE, figure, style


def legendre(n):
    a = [Fr(0)] * (n + 1)
    a[n % 2] = Fr(1)
    for k in range(n % 2, n - 1, 2):
        a[k + 2] = a[k] * Fr((k - n) * (k + n + 1), (k + 2) * (k + 1))
    s = sum(a)
    return [c / s for c in a]


def deriv(a):
    return [k * a[k] for k in range(1, len(a))] or [Fr(0)]


def mul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def integral(a):
    return sum(c * (1 - (-1) ** (k + 1)) / (k + 1) for k, c in enumerate(a))


P = [legendre(n) for n in range(7)]
assert P[5] == [0, Fr(15, 8), 0, Fr(-70, 8), 0, Fr(63, 8)]
for n, a in enumerate(P):
    d1, d2 = deriv(a), deriv(deriv(a))
    lhs = [Fr(0)] * (n + 3)
    for k, c in enumerate(d2):
        lhs[k] += c
        lhs[k + 2] -= c
    for k, c in enumerate(d1):
        lhs[k + 1] -= 2 * c
    for k, c in enumerate(a):
        lhs[k] += n * (n + 1) * c
    assert all(c == 0 for c in lhs)
    for m in range(7):
        want = Fr(2, 2 * n + 1) if m == n else 0
        assert integral(mul(a, P[m])) == want
TS = np.linspace(-1.0, 1.0, 2000)
VALS = [np.polyval([float(c) for c in a[::-1]], TS) for a in P]


def zeros(n):
    y = VALS[n]
    return [float(TS[k] - y[k] * (TS[k + 1] - TS[k]) / (y[k + 1] - y[k])) for k in range(len(TS) - 1)
            if y[k] * y[k + 1] < 0]


for n in range(6):
    assert len(zeros(n)) == n and np.max(np.abs(VALS[n])) <= 1 + 1e-12
    both = sorted([(z, 0) for z in zeros(n)] + [(z, 1) for z in zeros(n + 1)])
    assert all(p[1] != q[1] for p, q in zip(both, both[1:]))

ALT = ("Six polynomial curves over t from minus 1 to 1, all meeting at height 1 at t = 1. The constant P0 is a "
       "horizontal line at 1 and P1 is a diagonal line. The higher ones oscillate between minus 1 and 1 with more "
       "and more zeros, and their values at t = -1 alternate between 1 and -1.")
H_IN = 2.4
COLORS = ["ink", "series1", "series2", "series3", "series4", "series5"]
DASH = ["solid", "solid", "dashed", "solid", "dashed", "solid"]


@figure("n4-frob-legendre", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def legendre_fig(c):
    c.view(-1.25, 1.3, -1.2, 1.3)
    c.axes(-1.1, 1.15, -1.1, 1.2, xlabel="t", ylabel="y", xticks=[-1, -0.5, 0.5, 1], yticks=[-1, -0.5, 0.5, 1], halo=True)
    for n in range(6):
        c.path([(float(t), float(y)) for t, y in zip(TS, VALS[n])], color=COLORS[n], width=style.VECTOR,
               dash=DASH[n])
    for n, (t, pos) in enumerate([(-0.75, "above"), (0.55, "below right"), (0.2, "below"), (-0.45, "above"),
                                  (-0.66, "below left"), (0.82, "below")]):
        y = sum(float(cc) * t ** k for k, cc in enumerate(P[n]))
        c.label((t, y), f"P_{n}", pos=pos, color=COLORS[n], size="footnotesize")
