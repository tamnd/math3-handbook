"""N10, Chapter 10, fig:chao-shadowing. A pseudo-orbit of the cat map A(x, y) = (2x + y, x + y) mod 1 and the true
orbit that shadows it.

The pseudo-orbit y_0, ..., y_8 starts at (0.12, 0.31) and makes an error e_k of length at most delta = 0.03 at each
step, y_(k+1) = A y_k + e_k, with the errors drawn from a seeded random source. The true orbit x_k = y_k + u_k is
the one of the proof of the shadowing lemma: along the unstable direction u_k sums the later errors divided by
powers of lambda = (3 + sqrt 5)/2, and along the stable direction it sums the earlier ones multiplied by powers of
1/lambda. (a) The torus with y_k hollow, x_k in the accent and each pair joined. (b) The distance |x_k - y_k|
against k, under the bound sqrt 3 delta of the proof (dashed) and delta (dotted). The program checks that
x_(k+1) = A x_k mod 1 to 10^-9, that every error has length at most delta, and that |u_k| <= sqrt 3 delta.
"""

import math
import random

from mhb.figlib import FULL, figure, style

PHI = (1 + math.sqrt(5)) / 2
LAM = PHI ** 2
NU = math.sqrt(1 + PHI ** 2)
EU, ES = (PHI / NU, 1 / NU), (-1 / NU, PHI / NU)     # unit eigenvectors for lambda and 1/lambda
DELTA, N = 0.03, 8


def cat(p):
    return ((2 * p[0] + p[1]) % 1, (p[0] + p[1]) % 1)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def tdist(a, b):
    d = [(s - t + 0.5) % 1 - 0.5 for s, t in zip(a, b)]
    return math.hypot(*d)


rng = random.Random(10)
E = []
for _ in range(N):
    r, t = DELTA * math.sqrt(rng.random()), 2 * math.pi * rng.random()
    E.append((r * math.cos(t), r * math.sin(t)))
Y = [(0.12, 0.31)]
for e in E:
    q = cat(Y[-1])
    Y.append(((q[0] + e[0]) % 1, (q[1] + e[1]) % 1))
U = []
for k in range(N + 1):
    uu = sum(dot(E[k + j], EU) / LAM ** (j + 1) for j in range(N - k))
    us = -sum(dot(E[k - j], ES) / LAM ** (j - 1) for j in range(1, k + 1))
    U.append((uu * EU[0] + us * ES[0], uu * EU[1] + us * ES[1]))
X = [((y[0] + u[0]) % 1, (y[1] + u[1]) % 1) for y, u in zip(Y, U)]
assert all(math.hypot(*e) <= DELTA for e in E)
assert all(tdist(cat(X[k]), X[k + 1]) < 1e-9 for k in range(N))
assert all(math.hypot(*u) <= math.sqrt(3) * DELTA for u in U)
DIST = [tdist(x, y) for x, y in zip(X, Y)]
assert all(abs(d - math.hypot(*u)) < 1e-12 for d, u in zip(DIST, U))
SB = 110.0     # panel (b) stretches the distance by SB

ALT = ("Two panels. Left: the unit square, with nine pairs of points numbered 0 to 8 scattered over it; in each pair "
       "a hollow dot and a dot in the accent lie close together, joined by a short segment. Right: nine bars for the "
       "distances between the pairs, all below a dashed line at the square root of 3 times delta, and even below a "
       "dotted line at delta.")


@figure("n10-chao-shadowing", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def shadowing(a, b):
    a.view(-0.05, 1.05, -0.05, 1.05)
    a.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=style.AXIS, closed=True)
    for k, (x, y) in enumerate(zip(X, Y)):
        a.segment(x, y, color="muted", width=style.CTRL)
        a.point(y, color="ink", r=1.7, hollow=True)
        a.point(x, color="accent", r=1.7)
        a.label(y, str(k), pos="above left" if y[0] > x[0] else "above right", size="footnotesize", gap=2.5)
    a.caption = "the torus"
    b.view(-1.4, N + 1.2, -0.012 * SB, 0.062 * SB)
    b.axes(-0.5, N + 0.6, 0, 0.055 * SB, xlabel="k", ylabel="", xticks=list(range(N + 1)), yticks=[],
           origin=(-0.5, 0), zero="", over=0.3)
    for k, d in enumerate(DIST):
        b.path([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, SB * d), (k - 0.3, SB * d)], color="accent", closed=True,
               width=style.CTRL, fill="accent!35")
    b.segment((-0.5, SB * math.sqrt(3) * DELTA), (N + 0.6, SB * math.sqrt(3) * DELTA), color="ink", dash="dashed",
              width=style.CTRL)
    b.segment((-0.5, SB * DELTA), (N + 0.6, SB * DELTA), color="muted", dash="dotted", width=style.CTRL)
    b.label((-0.5, SB * math.sqrt(3) * DELTA), r"\sqrt{3}\,\delta", pos="left", size="footnotesize")
    b.label((-0.5, SB * DELTA), r"\delta", pos="left", size="footnotesize")
    b.caption = r"$|x_k - y_k|$"
