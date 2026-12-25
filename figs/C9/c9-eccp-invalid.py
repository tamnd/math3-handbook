"""C9, Chapter 7, fig:eccp-invalid. The small groups that an invalid curve attack reaches on the prime curve.

The receiver holds k = 437 on y^2 = x^3 - 3x + 41 over F_1019 and computes kQ with formulas that use a = -3 but not b.
The program builds, for l = 2, 3, 5, 7, 11, the point Q of order l of the text on y^2 = x^3 - 3x + b' (b' = 0 has
1020 points, b' = 11 has 1001), and asserts that Q lies on that curve, that Q has order l, and the answer kQ. It draws
the l multiples jQ on a circle, with O at the top, and marks the answer, which is (k mod l)Q. It asserts that the
residues join to 437 modulo 2310 by the Chinese remainder theorem.
"""

import math

from mhb.figlib import figure, style, tint

p, a, k = 1019, -3, 437


def add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0:
        return None
    if P == Q:
        lam = (3 * P[0] * P[0] + a) * pow(2 * P[1], -1, p) % p
    else:
        lam = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, p) % p
    x = (lam * lam - P[0] - Q[0]) % p
    return (x, (lam * (P[0] - x) - P[1]) % p)


def mul(n, P):
    R = None
    for bit in bin(n)[2:]:
        R = add(R, R)
        if bit == "1":
            R = add(R, P)
    return R


def count(bb):
    return p + 1 + sum((1 if pow(z, (p - 1) // 2, p) == 1 else -1) if z else 0
                       for z in ((x ** 3 + a * x + bb) % p for x in range(p)))


assert count(41) == 1021 and count(0) == 1020 and count(11) == 1001
DATA = [(2, 0, (0, 0), (0, 0)), (3, 0, (581, 315), (581, 704)), (5, 0, (612, 34), (869, 846)),
        (7, 11, (78, 268), (800, 737)), (11, 11, (83, 396), (475, 862))]
RES = []
for l, bb, Q, R in DATA:
    assert (Q[1] ** 2 - Q[0] ** 3 - a * Q[0] - bb) % p == 0
    assert mul(l, Q) is None and all(mul(j, Q) is not None for j in range(1, l))
    assert mul(k, Q) == R
    r = next(j for j in range(l) if mul(j, Q) == R)
    assert r == k % l
    RES.append(r)
x, m = 0, 1
for (l, *_), r in zip(DATA, RES):
    while x % l != r:
        x += m
    m *= l
assert (x, m) == (437, 2310)

ALT = ("Five circles of dots, for l = 2, 3, 5, 7 and 11. The dots of a circle are the multiples jQ of a point Q of "
       "order l on a curve y^2 = x^3 - 3x + b', with b' = 0 for the first three and b' = 11 for the last two. The "
       "point O is a hollow dot at the top, and Q is the next dot. The answer kQ of the receiver is a filled dot "
       "of the accent colour, and under each circle stands the residue of k modulo l: 1, 2, 2, 3 and 8. A line "
       "below says that the residues give k = 437 modulo 2310.")

RAD = {2: 0.55, 3: 0.6, 5: 0.75, 7: 0.95, 11: 1.25}


@figure("c9-eccp-invalid", size=(5.2, 2.0), aspect="equal", alt=ALT)
def invalid(c):
    c.view(-0.5, 11.7, -2.8, 1.75)
    cx = 0.0
    for (l, bb, Q, R), r in zip(DATA, RES):
        rad = RAD[l]
        cx += rad
        c.circle((cx, 0), rad, color=tint("ink", 0.7), width=style.CONSTR)
        for j in range(l):
            t = math.pi / 2 - 2 * math.pi * j / l
            pt = (cx + rad * math.cos(t), rad * math.sin(t))
            if j == 0:
                c.point(pt, color="ink", hollow=True, r=1.6)
            elif j == r:
                c.point(pt, color="accent", r=2.0)
            else:
                c.point(pt, color=tint("ink", 0.4), r=1.3)
        c.label((cx, rad), "O", pos="above", size="scriptsize", gap=3)
        c.label((cx, -1.55), r"k \equiv %d \ (\mathrm{mod}\ %d)" % (r, l), size="scriptsize", pos="center")
        c.label((cx, -1.95), "b' = %d" % bb, size="scriptsize", pos="center")
        cx += rad + 0.75
    c.label((5.6, -2.55), r"k \equiv 437 \ (\mathrm{mod}\ 2310)", size="footnotesize", pos="center")
