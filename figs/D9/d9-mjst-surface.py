"""D9, Chapter 10, fig:mjst-surface. The function J = Lambda_{1/2} on the unit square. Panel (a): the level curves
J = 0.1, ..., 0.9, each from (c, 1) to (1, c), with the diagonal a = b dashed. Panel (b): the sections
a -> J(a, 1/2) (concave) and a -> J(a, a) (convex), which meet at (1/2, 1/3).

J is computed by the angle formula J(a, b) = ab + (1/(2 pi)) int_0^{arcsin rho} exp(-(s^2 - 2 s t sin u + t^2) /
(2 cos^2 u)) du with Simpson's rule, and checked against the formula int_{-inf}^s phi(x) Phi((t - rho x)/sigma) dx.
The program checks the value 1/3, the signs of the second differences of the two sections, and that each level curve
has b decreasing in a.
"""

import math

from mhb.figlib import figure, style

RHO = 0.5
SIG = math.sqrt(1 - RHO ** 2)
TH = math.asin(RHO)


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def inv(p):
    lo, hi = -12.0, 12.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if Phi(mid) < p else (lo, mid)
    return (lo + hi) / 2


def J(a, b, n=60):
    if a <= 0 or b <= 0:
        return 0.0
    if a >= 1:
        return b
    if b >= 1:
        return a
    s, t = inv(a), inv(b)
    h = TH / n
    tot = 0.0
    for k in range(n + 1):
        u = k * h
        w = 1 if k in (0, n) else (4 if k % 2 else 2)
        tot += w * math.exp(-(s * s - 2 * s * t * math.sin(u) + t * t) / (2 * math.cos(u) ** 2))
    return a * b + tot * h / 3 / (2 * math.pi)


def J_by_x(a, b, n=4000):
    s, t = inv(a), inv(b)
    lo = -12.0
    h = (s - lo) / n
    tot = 0.0
    for k in range(n + 1):
        x = lo + k * h
        w = 1 if k in (0, n) else (4 if k % 2 else 2)
        tot += w * phi(x) * Phi((t - RHO * x) / SIG)
    return tot * h / 3


assert abs(J(0.5, 0.5) - 1 / 3) < 1e-10
for a, b in ((0.1, 0.1), (0.2, 0.7), (0.9, 0.4), (0.05, 0.95)):
    assert abs(J(a, b) - J_by_x(a, b)) < 1e-7, (a, b)
assert abs(J(0.1, 0.1) - 0.032402) < 5e-7

N = 80
A = [k / N for k in range(N + 1)]
ROW = [J(a, 0.5) for a in A]
DIAG = [J(a, a) for a in A]
for k in range(1, N):
    assert ROW[k - 1] - 2 * ROW[k] + ROW[k + 1] < 0
    assert DIAG[k - 1] - 2 * DIAG[k] + DIAG[k + 1] > 0


def solve_b(a, c):
    lo, hi = 0.0, a
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if J(a, mid) < c else (lo, mid)
    return (lo + hi) / 2


def level(c):
    lo, hi = c, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if J(mid, mid) < c else (lo, mid)
    d = (lo + hi) / 2
    half = [(d + (1 - d) * k / 30, 0.0) for k in range(31)]
    half = [(a, solve_b(a, c)) if 0 < k < 30 else (a, d if k == 0 else c) for k, (a, _) in enumerate(half)]
    for (a0, b0), (a1, b1) in zip(half, half[1:]):
        assert b1 <= b0 + 1e-12
    return [(b, a) for a, b in reversed(half)] + half[1:]


LEVELS = [k / 10 for k in range(1, 10)]
CURVES = [level(c) for c in LEVELS]

ALT = ("Two panels. Left: the unit square with axes a and b, nine level curves that bend toward the lower left "
       "corner and run from the top edge to the right edge, symmetric about the dashed diagonal; the levels 0.1, 0.5 "
       "and 0.9 are written to the right of the square. Right: axes a and J from 0 to 1, a solid curve that rises "
       "from 0 to one half and bends down, and a dashed curve that rises from 0 to 1 and bends up; they cross at a "
       "dot at a = one half, J = one third.")


@figure("d9-mjst-surface", size=(5.0, 2.45), panels=2, alt=ALT)
def draw(p, q):
    p.axes(0, 1, 0, 1, xlabel="a", ylabel="b", xticks=[0.5, 1], yticks=[0.5, 1], over=0.08)
    p.segment((0, 1), (1, 1), color="muted", width=style.CONSTR)
    p.segment((1, 0), (1, 1), color="muted", width=style.CONSTR)
    p.segment((0, 0), (1, 1), color="muted", width=style.CONSTR, dash="dashed")
    for c, pts in zip(LEVELS, CURVES):
        p.curve(pts, color="series1", width=style.CTRL)
        if c in (0.1, 0.5, 0.9):
            p.label((1, c), f"{c:.1f}", pos="right", size="footnotesize", gap=3)
    q.axes(0, 1, 0, 1, xlabel="a", ylabel="J", xticks=[0.5, 1], yticks=[0.5, 1], over=0.08)
    q.curve(list(zip(A, ROW)), color="series1")
    q.curve(list(zip(A, DIAG)), color="series2", dash="dashed")
    q.point((0.5, 1 / 3))
