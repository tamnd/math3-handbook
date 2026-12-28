"""A15, Chapter 8, fig:pslq-iwasawa. The five groups A_x of PSL_2(4) on the five points of the projective line over F_4."""

from itertools import product
from math import cos, pi, sin

from mhb.figlib import FULL, figure

# F_4 = {0, 1, w, w^2} as 0, 1, 2, 3 with the sum XOR; 4 is the point at infinity
LOG = {1: 0, 2: 1, 3: 2}
EXP = {k: v for v, k in LOG.items()}


def mul(a, b):
    return EXP[(LOG[a] + LOG[b]) % 3] if a and b else 0


def act(m, x):
    u, v = (1, 0) if x == 4 else (x, 1)
    a, b, c, d = m
    s, t = mul(a, u) ^ mul(b, v), mul(c, u) ^ mul(d, v)
    return 4 if t == 0 else mul(s, EXP[-LOG[t] % 3])


GROUP = {tuple(act(m, x) for x in range(5)) for m in product(range(4), repeat=4) if mul(m[0], m[3]) ^ mul(m[1], m[2])}
assert len(GROUP) == 60
A = {x: sorted((g for g in GROUP if [y for y in range(5) if g[y] == y] == [x]), key=lambda g: g[(x + 1) % 5]) for x in range(5)}
assert all(len(a) == 3 and all(g[g[y]] == y for g in a for y in range(5)) for a in A.values())
NAMES = ["0", "1", r"\omega", r"\omega^2", r"\infty"]
ALT = ("Five rows with three small pictures each. A picture has five dots in a row, for the points 0, 1, omega, omega squared and infinity. In each row one dot is large, "
       "the first dot in the first row, the second dot in the second row, and so on. The rows have the labels A0, A1, A omega, A omega squared and A infinity. Two arcs join the other four dots in pairs. The three pictures of a row show the three ways to form the pairs.")


@figure("a15-pslq-iwasawa", size=(FULL, 3.3), alt=ALT)
def iwasawa(c):
    dx, dy, w = 0.62, 1.2, 3.9
    for x in range(5):
        y0 = -dy * x
        c.label((-1.05, y0 + 0.15), "A_{" + NAMES[x] + "}", pos="center", size="small")
        for k, g in enumerate(A[x]):
            for u in range(5):
                v = g[u]
                if u < v:
                    p, q = w * k + dx * u, w * k + dx * v
                    c.path([((p + q) / 2 - (q - p) / 2 * cos(pi * t), y0 + (0.2 + 0.17 * (v - u)) * sin(pi * t)) for t in (j / 24 for j in range(25))], color="accent", width=1.0)
                c.point((w * k + dx * u, y0), r=4.0 if u == x else 2.2, color="accent" if u == x else "ink")
    for k in range(3):
        for u in range(5):
            c.label((w * k + dx * u, -4 * dy - 0.38), NAMES[u], pos="center", size="scriptsize", color="muted")
