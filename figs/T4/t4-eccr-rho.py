"""T4, Chapter 7, fig:eccr-rho.

The rho walk of ex:eccr-rho on y^2 = x^3 + x + 1 over F_101, with G = (8, 4) of order 105 and Q = (64, 66). The walk
starts at R_0 = G and moves by R -> R + G, 2R or R + Q as x(R) is 0, 1 or 2 modulo 3. The 13 points R_0, ..., R_12 of
the tail lie on a line and the 15 points R_13, ..., R_27 of the loop on a circle; an arrow from R_27 back to R_13 =
(66, 97) closes the loop. The points R_0, R_12, R_13 and R_27 are labelled.

The method: the program runs the walk with exact arithmetic, keeping R = aG + bQ, and checks that the first repeat
is R_28 = R_13 = (66, 97) with (a, b) = (37, 41) and (4, 35), and that Q = 47G.
"""

import math

from mhb.figlib import figure

P, N = 101, 105


def add(A, B):
    if A is None:
        return B
    if B is None:
        return A
    if A[0] == B[0] and (A[1] + B[1]) % P == 0:
        return None
    if A == B:
        lam = (3 * A[0] * A[0] + 1) * pow(2 * A[1], -1, P) % P
    else:
        lam = (B[1] - A[1]) * pow(B[0] - A[0], -1, P) % P
    x = (lam * lam - A[0] - B[0]) % P
    return (x, (lam * (A[0] - x) - A[1]) % P)


def mul(n, Q):
    R = None
    for d in bin(n)[2:]:
        R = add(R, R)
        if d == "1":
            R = add(R, Q)
    return R


G = (8, 4)
Q = (64, 66)
assert mul(47, G) == Q


def step(R, a, b):
    if R is None:
        return G, (a + 1) % N, b
    s = R[0] % 3
    if s == 0:
        return add(R, G), (a + 1) % N, b
    if s == 1:
        return add(R, R), 2 * a % N, 2 * b % N
    return add(R, Q), a, (b + 1) % N


WALK, seen, R, a, b = [], {}, G, 1, 0
while R not in seen:
    seen[R] = len(WALK)
    WALK.append((R, a, b))
    R, a, b = step(R, a, b)
MU, LAM = seen[R], len(WALK) - seen[R]
assert MU == 13 and LAM == 15 and R == (66, 97)
assert WALK[13][1:] == (37, 41) and (a, b) == (4, 35)

ALT = ("A shape like the Greek letter rho. A straight tail of 13 dots runs from R_0 = G at the lower left up to "
       "R_12, and joins a loop of 15 dots on a circle, from R_13 = (66, 97) round to R_27. An arrow from R_27 "
       "returns to R_13.")


@figure("t4-eccr-rho", size=(3.0, 3.6), aspect="equal", alt=ALT)
def rho(c):
    c.view(-2.8, 6.8, -2.5, 9.0)
    cx, cy, r = 2.2, 6.6, 2.2
    top = (cx, cy - r)
    tail = [(top[0] - 0.0, top[1] - 0.5 * (MU - i)) for i in range(MU)]
    loop = []
    for j in range(LAM):
        t = -math.pi / 2 - 2 * math.pi * j / LAM
        loop.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    c.polyline(tail + [loop[0]], color="muted", width=0.6)
    c.polyline(loop, color="muted", width=0.6)
    c.arrow(loop[-1], loop[0], color="accent")
    for p in tail:
        c.point(p, r=1.4)
    for p in loop:
        c.point(p, color="accent", r=1.4)
    c.label(tail[0], "R_0 = G", pos="right", size="footnotesize")
    c.label(tail[-1], "R_{12}", pos="right", size="footnotesize")
    c.label((cx, cy - r + 0.8), "R_{13} = (66, 97)", pos="center", size="footnotesize")
    c.label(loop[-1], "R_{27}", pos="right", size="footnotesize")
