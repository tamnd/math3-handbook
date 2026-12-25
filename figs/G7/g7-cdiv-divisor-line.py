"""G7, Chapter 8, fig:cdiv-divisor-line. Three lines on y^2 = x^3 - x: L through p, q, r, the tangent T at p, and the
vertical line M through r, r' and O.

On y = m x + b the cubic is x^3 - m^2 x^2 - ..., so the three x-coordinates have the sum m^2. The program finds the points
in this way, checks them on the curve, and checks that the divisors of L/M and T/L have degree 0.
"""

import math
from collections import Counter

from mhb.figlib import WIDE, figure, style


def y(x):
    return math.sqrt(max(x**3 - x, 0.0))


def on(p):
    return abs(p[1]**2 - p[0]**3 + p[0]) < 1e-9


P = (-0.5, y(-0.5))
M = 0.55
B = P[1] - M * P[0]
# (x + 1/2)(x^2 + u x + w) = x^3 - M^2 x^2 - (1 + 2MB)x - B^2
u = -M * M - 0.5
w = -2 * B * B
root = math.sqrt(u * u - 4 * w)
Q, R = ((x, M * x + B) for x in ((-u - root) / 2, (-u + root) / 2))
mt = (3 * P[0]**2 - 1) / (2 * P[1])
S = (mt**2 - 2 * P[0], P[1] + mt * (mt**2 - 3 * P[0]))
R1 = (R[0], -R[1])
assert all(map(on, (P, Q, R, S, R1))) and abs(P[0] + Q[0] + R[0] - M * M) < 1e-9
L, T, V = Counter("pqr"), Counter("pps"), Counter(["r", "r'", "O"])
for f, g, want in ((L, V, {"p": 1, "q": 1, "r'": -1, "O": -1}), (T, L, {"p": 1, "s": 1, "q": -1, "r": -1})):
    d = {k: f[k] - g[k] for k in f | g if f[k] != g[k]}
    assert d == want and sum(d.values()) == 0

ALT = ("A real cubic with an oval and a branch. The line L goes through q and p on the oval and r on the branch. The tangent "
       "T at p meets the branch in s. A vertical line M goes through r and its mirror point r'.")


@figure("g7-cdiv-divisor-line", size=(WIDE * 0.95, 2.7), alt=ALT, aspect="auto")
def lines(c):
    c.view(-1.7, 2.7, -2.4, 2.5)
    c.line(P, R, color="accent", width=style.VECTOR)
    c.line(P, S, color="accent", width=style.VECTOR, dash="dashed")
    c.line(R, R1, color="muted", width=style.VECTOR)
    n = 120
    xs = [-(1 - math.cos(math.pi * i / n)) / 2 for i in range(n + 1)]
    c.polygon([(x, y(x)) for x in xs] + [(x, -y(x)) for x in reversed(xs)], color="ink", width=style.CURVE)
    ys = [1 + 1.2 * (i / n)**2 for i in range(n + 1)]
    c.curve([(x, y(x)) for x in reversed(ys)] + [(x, -y(x)) for x in ys], color="ink")
    for p, name, pos in ((P, "p", "above"), (Q, "q", "above left"), (R, "r", "above left"), (S, "s", "above left"),
                         (R1, "r'", "below left")):
        c.point(p, color="ink")
        c.label(p, name, pos=pos, size="footnotesize", gap=4)
    c.label((0.6, B + 0.6 * M), "L", pos="above left", color="accent", size="footnotesize", gap=3)
    c.label((2.3, P[1] + mt * 2.8), "T", pos="above", color="accent", size="footnotesize", gap=4)
    c.label((R[0], 0.9), "M", pos="right", color="muted", size="footnotesize", gap=4)
