"""A8, Chapter 6, fig:mck-little-group. The characters of the translations of F_20 and the action of x -> 2x.

The program builds F_20 as the maps x -> ax + b of Z/5 with a != 0, and the characters theta_c of the translations,
theta_c(x -> x + b) = zeta^(cb). It conjugates by s = (x -> 2x) and checks that s.theta_c(t) = theta_c(s^-1 t s) is
theta_{3c}, so that s sends 1 -> 3 -> 4 -> 2 -> 1 and fixes 0. It checks that the subgroup C_4 of the maps x -> ax
has the two orbits {0} and {1, 2, 3, 4}, with the little groups C_4 and 1, and the degree count
4 * 1 + 1 * 4^2 = 20.
"""

import cmath
import math

from mhb.figlib import figure

N = 5
ZETA = cmath.exp(2j * math.pi / N)
G = [(a, b) for a in range(1, N) for b in range(N)]


def mul(g, h):
    return ((g[0] * h[0]) % N, (g[0] * h[1] + g[1]) % N)


def inv(g):
    a = pow(g[0], -1, N)
    return (a, (-a * g[1]) % N)


def act(s, c):
    vals = []
    for b in range(N):
        x = mul(mul(inv(s), (1, b)), s)
        assert x[0] == 1
        vals.append(ZETA ** (c * x[1]))
    return next(d for d in range(N) if all(abs(v - ZETA ** (d * b)) < 1e-12 for b, v in enumerate(vals)))


S = (2, 0)
MOVE = {c: act(S, c) for c in range(N)}
assert MOVE == {0: 0, 1: 3, 3: 4, 4: 2, 2: 1}
ORBITS = {frozenset(act((a, 0), c) for a in range(1, N)) for c in range(N)}
assert ORBITS == {frozenset({0}), frozenset({1, 2, 3, 4})}
assert 4 * 1 + 1 * 4 ** 2 == len(G)

ALT = ("A unit circle with five points zeta^c, c = 0 to 4, labeled theta 0 to theta 4. Accent arrows form the cycle "
       "theta 1 to theta 3 to theta 4 to theta 2 and back to theta 1. The point theta 0 on the right has no arrow.")


@figure("a8-mck-little-group", size=(3.6, 2.6), alt=ALT)
def little(c):
    r = 2.6
    c.circle((0, 0), r, color="muted", width=0.5)
    pts = [(r * (ZETA ** k).real, r * (ZETA ** k).imag) for k in range(N)]
    for a in (1, 3, 4, 2):
        b = MOVE[a]
        p, q = pts[a], pts[b]
        t = 0.1
        c.arrow((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])),
                (q[0] - t * (q[0] - p[0]), q[1] - t * (q[1] - p[1])), color="accent", width=0.8)
    places = {0: "right", 1: "above right", 2: "above left", 3: "below left", 4: "below right"}
    for k, p in enumerate(pts):
        c.point(p, r=2.0)
        c.label(p, r"\theta_%d" % k, pos=places[k], size="footnotesize")
