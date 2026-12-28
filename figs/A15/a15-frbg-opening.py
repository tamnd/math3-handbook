"""A15, Chapter 6, fig:frbg-opening. The stabilizers of 0 in the two groups of order 72 on the nine points of F_9."""

import math

from mhb.figlib import FULL, figure

PTS = [(s, t) for s in range(3) for t in range(3)]


def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3


def cube(x):
    return mul(x, mul(x, x))


W = (1, 1)
A = {x: mul(W, x) for x in PTS}
B = {x: mul((0, 1), x) for x in PTS}
C = {x: mul(W, cube(x)) for x in PTS}


def cycle(f, x):
    out = [x]
    while f[out[-1]] != x:
        out.append(f[out[-1]])
    return out


assert len(cycle(A, (1, 0))) == 8
for f in (B, C):
    assert all(len(cycle(f, x)) == (1 if x == (0, 0) else 4) for x in PTS)
assert all(B[B[x]] == C[C[x]] and B[C[x]] == C[B[B[B[x]]]] for x in PTS)
POWERS = cycle(A, (1, 0))
AT = {(0, 0): (0.0, 0.0)} | {x: (1.32 * math.sin(math.radians(45 * k)), 1.32 * math.cos(math.radians(45 * k))) for k, x in enumerate(POWERS)}
ALT = ("Two pictures of eight numbered circles in a ring, with a circle 0 in the middle. Left: eight arrows go around the ring from each circle to the next one. "
       "Right: solid arrows form two squares with four arrows each, and dashed arrows form two other closed paths with four arrows each. No arrow touches 0.")


def name(x):
    s, t = x
    i = {0: "", 1: "i", 2: "2i"}[t]
    return (str(s) if s or not t else "") + ("+" if s and t else "") + i


def arrow(c, x, y, dx, **kw):
    (px, py), (qx, qy) = AT[x], AT[y]
    d = math.dist((px, py), (qx, qy))
    a, b = 0.225 * (qx - px) / d, 0.225 * (qy - py) / d
    c.segment((dx + px + a, py + b), (dx + qx - a, qy - b), arrow="->", **kw)


@figure("a15-frbg-opening", size=(FULL, 2.7), alt=ALT)
def opening(c):
    for dx in (0, 3.9):
        for x, (u, v) in AT.items():
            c.circle((dx + u, v), 0.21, color="ink" if x != (0, 0) else "muted", width=0.8)
            c.label((dx + u, v), name(x), pos="center", size="scriptsize")
    for x in POWERS:
        arrow(c, x, A[x], 0, color="accent", width=1.3)
        arrow(c, x, B[x], 3.9, color="accent", width=1.3)
        arrow(c, x, C[x], 3.9, color="ink", width=0.9, dash="dashed")
    c.label((0, -1.85), r"x \mapsto (1+i)x", pos="center", size="small")
    c.label((3.9, -1.85), r"x \mapsto ix, \quad x \mapsto (1+i)x^3", pos="center", size="small")
