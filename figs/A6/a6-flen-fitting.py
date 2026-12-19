"""A6, Chapter 9, fig:flen-fitting. The chains ker A^k and A^k(Q^3) for A = [[2, 1, 1], [0, 0, 1], [0, 0, 0]].

Left: the dimensions of ker A^k for k = 1 to 5 as dots joined by lines. Right: the dimensions of A^k(Q^3). A dashed
line marks k = 2, where both chains stop. The program computes the ranks of the powers with fractions and checks
the dimensions 1, 2, 2 and 2, 1, 1.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

A = [[Fraction(x) for x in row] for row in [[2, 1, 1], [0, 0, 1], [0, 0, 0]]]


def mul(p, q):
    return [[sum(p[i][k] * q[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def rank(m):
    m = [row[:] for row in m]
    r = 0
    for col in range(3):
        piv = next((i for i in range(r, 3) if m[i][col] != 0), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(3):
            if i != r and m[i][col] != 0:
                f = m[i][col] / m[r][col]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
    return r


KS = range(1, 6)
POW, P = {}, A
for k in KS:
    POW[k] = P
    P = mul(P, A)
IM = [rank(POW[k]) for k in KS]
KER = [3 - r for r in IM]
assert IM[:3] == [2, 1, 1] and KER[:3] == [1, 2, 2] and IM[2:] == [1, 1, 1]

ALT = ("Two small plots against k from 1 to 5. Left: the dimension of the kernel of A to the k, with the values 1, 2, "
       "2, 2, 2. Right: the dimension of the image of A to the k, with the values 2, 1, 1, 1, 1. A dashed line at "
       "k equals 2 marks where both chains stop.")

SX, SY, GAP = 0.45, 0.45, 3.4


def plot(c, x0, vals, title):
    c.path([(x0, 0), (x0 + SX * 5.6, 0)], color="muted", width=0.5)
    c.path([(x0, 0), (x0, SY * 3.3)], color="muted", width=0.5)
    for h in range(1, 4):
        c.label((x0 - 0.05, SY * h), str(h), pos="left", size="footnotesize", color="muted")
        c.path([(x0, SY * h), (x0 + SX * 5.6, SY * h)], color="light", width=0.3)
    for k in KS:
        c.label((x0 + SX * k, -0.05), str(k), pos="below", size="footnotesize", color="muted")
    pts = [(x0 + SX * k, SY * v) for k, v in zip(KS, vals)]
    c.path(pts, color="accent", width=1.0)
    for p in pts:
        c.point(p, color="accent", r=1.6)
    c.path([(x0 + 2 * SX, 0), (x0 + 2 * SX, SY * 3.1)], color="muted", width=0.5, dash="dashed")
    c.label((x0 + SX * 2.8, SY * 3.5), title, pos="center", size="footnotesize")


@figure("a6-flen-fitting", size=(FULL, 1.9), alt=ALT)
def fitting(c):
    plot(c, 0.0, KER, r"\dim \ker A^k")
    plot(c, GAP, IM, r"\dim A^k(\mathbb{Q}^3)")
