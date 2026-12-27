"""C9, Chapter 7, fig:eccp-distortion. The group E[17] of y^2 = x^3 + x over the field with 1019^2 elements.

The field is F_1019(i) with i^2 = -1. The program takes P = (568, 136), of order 17, and its image phi(P) = (-568, 136i)
under the distortion map phi(x, y) = (-x, iy). It asserts that phi(P) lies on the curve, that the 289 points
aP + b phi(P) with 0 <= a, b < 17 are distinct, so that they are all of E[17], that phi(phi(P)) = -P, and that the
Frobenius map, which conjugates both coordinates, sends aP + b phi(P) to aP - b phi(P). It also asserts that the
points with b = 0 have both coordinates in F_1019, and that the points with a = 0 have x in F_1019 and y in i F_1019.
A dot at (a, b) stands for aP + b phi(P).
"""

import math

from mhb.figlib import figure, style, tint

p = 1019


def fadd(u, v):
    return ((u[0] + v[0]) % p, (u[1] + v[1]) % p)


def fsub(u, v):
    return ((u[0] - v[0]) % p, (u[1] - v[1]) % p)


def fmul(u, v):
    return ((u[0] * v[0] - u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)


def finv(u):
    r = pow((u[0] * u[0] + u[1] * u[1]) % p, -1, p)
    return (u[0] * r % p, -u[1] * r % p)


def on(R):
    x, y = R
    return fmul(y, y) == fadd(fmul(fmul(x, x), x), x)


def add(R, S):
    if R is None:
        return S
    if S is None:
        return R
    if R[0] == S[0] and fadd(R[1], S[1]) == (0, 0):
        return None
    if R == S:
        lam = fmul(fadd(fmul((3, 0), fmul(R[0], R[0])), (1, 0)), finv(fmul((2, 0), R[1])))
    else:
        lam = fmul(fsub(S[1], R[1]), finv(fsub(S[0], R[0])))
    x = fsub(fsub(fmul(lam, lam), R[0]), S[0])
    return (x, fsub(fmul(lam, fsub(R[0], x)), R[1]))


def mul(k, R):
    out = None
    for _ in range(k):
        out = add(out, R)
    return out


def phi(R):
    return None if R is None else (fsub((0, 0), R[0]), fmul((0, 1), R[1]))


def frob(R):
    return None if R is None else ((R[0][0], -R[0][1] % p), (R[1][0], -R[1][1] % p))


P = ((568, 0), (136, 0))
D = phi(P)
assert on(P) and on(D) and D == ((451, 0), (0, 136))
assert mul(17, P) is None and mul(17, D) is None and mul(1, phi(D)) == ((568, 0), (p - 136, 0))
GRID = {(a, b): add(mul(a, P), mul(b, D)) for a in range(17) for b in range(17)}
assert len(set(GRID.values())) == 289
for (a, b), R in GRID.items():
    assert frob(R) == GRID[(a, -b % 17)]
    if R is not None and b == 0:
        assert R[0][1] == 0 and R[1][1] == 0
    if R is not None and a == 0:
        assert R[0][1] == 0 and R[1][0] == 0

ALT = ("A square grid of 17 by 17 dots for the points aP + b phi(P). The bottom row, b = 0, is the group of P, whose "
       "points have coordinates in F_1019. The left column, a = 0, is the group of phi(P). A curved arrow labelled phi "
       "goes from the bottom row to the left column, since phi sends aP to a phi(P). A vertical double arrow shows that Frobenius "
       "reflects the grid, b to -b.")


@figure("c9-eccp-distortion", size=(4.2, 3.0), aspect="equal", alt=ALT)
def distortion(c):
    c.view(-3.2, 21.5, -2.6, 17.6)
    c.scatter([(a, b) for (a, b) in GRID if a and b], color=tint("ink", 0.5), r=1.1)
    c.segment((0, 0), (16.6, 0), color="accent", width=style.CTRL)
    c.segment((0, 0), (0, 16.6), color="accent", width=style.CTRL)
    c.label((16, 0), r"\langle P \rangle \subset E(\mathbb{F}_{1019})", pos="below", size="footnotesize", gap=4)
    c.label((0, 16.4), r"\langle \phi(P) \rangle", pos="above", size="footnotesize", gap=3)
    c.label((1, 0), r"P", pos="below", size="footnotesize", gap=3)
    c.label((0, 1), r"\phi(P)", pos="left", size="footnotesize", gap=3)
    arc = [(5 * math.cos(t * math.pi / 40), 5 * math.sin(t * math.pi / 40)) for t in range(2, 19)]
    c.path(arc, color="ink", width=style.CTRL, arrow="->")
    c.label(arc[8], r"\phi", pos="above right", size="footnotesize", gap=2)
    for k in range(17):
        c.point((k, 0), color="accent", r=1.5)
        c.point((0, k), color="accent", r=1.5)
    c.arrow((18.6, 8.5), (18.6, 14.5), width=style.CTRL)
    c.arrow((18.6, 8.5), (18.6, 2.5), width=style.CTRL)
    c.label((18.6, 8.5), r"b \mapsto -b", pos="right", size="scriptsize", gap=3)
    c.text((18.6, 15.4), "Frobenius", size="scriptsize")
