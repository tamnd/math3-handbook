"""C9, Chapter 7, fig:eccp-ladder. The ladder on one coordinate for n = 11 on a Montgomery curve over F_1019.

The curve is -31 v^2 = u^3 - 33 u^2 + u over F_1019, the Montgomery form of the Edwards curve with d = 34, and
P = (72, 24). The program runs the ladder with the projective formulas on u alone and asserts the pairs
(u(R0), u(R1)) = (72, 503), (503, 310), (962, 544), (1005, 47) after the digits 1, 0, 1, 1. It also checks each
pair against the full chord and tangent law and asserts that R1 - R0 = P in every column.
"""

from mhb.figlib import figure, style

p, A, B = 1019, 1019 - 33, 1019 - 31
P = (72, 24)
assert (B * P[1] ** 2 - (P[0] ** 3 + A * P[0] ** 2 + P[0])) % p == 0


def inv(z):
    return pow(z, -1, p)


def add(Q1, Q2):
    if Q1 is None:
        return Q2
    if Q2 is None:
        return Q1
    (u1, v1), (u2, v2) = Q1, Q2
    if u1 == u2 and (v1 + v2) % p == 0:
        return None
    if Q1 == Q2:
        lam = (3 * u1 * u1 + 2 * A * u1 + 1) * inv(2 * B * v1) % p
    else:
        lam = (v2 - v1) * inv(u2 - u1) % p
    u3 = (B * lam * lam - A - u1 - u2) % p
    return (u3, (lam * (u1 - u3) - v1) % p)


def neg(Q):
    return None if Q is None else (Q[0], (-Q[1]) % p)


def xdbl(X, Z):
    return ((X * X - Z * Z) ** 2 % p, 4 * X * Z * (X * X + A * X * Z + Z * Z) % p)


def xadd(X0, Z0, X1, Z1):
    f, g = (X0 - Z0) * (X1 + Z1), (X0 + Z0) * (X1 - Z1)
    return ((f + g) ** 2 % p, P[0] * (f - g) ** 2 % p)


DIGITS = [1, 0, 1, 1]
r0, r1 = (1, 0), (P[0], 1)
R0, R1 = None, P
COLS = []
for b in DIGITS:
    s = xadd(*r0, *r1)
    if b:
        r0, r1 = s, xdbl(*r1)
        R0, R1 = add(R0, R1), add(R1, R1)
    else:
        r0, r1 = xdbl(*r0), s
        R0, R1 = add(R0, R0), add(R0, R1)
    u0, u1 = r0[0] * inv(r0[1]) % p, r1[0] * inv(r1[1]) % p
    assert (u0, u1) == (R0[0], R1[0]) and add(R1, neg(R0)) == P
    COLS.append((b, u0, u1))
assert [(u0, u1) for _, u0, u1 in COLS] == [(72, 503), (503, 310), (962, 544), (1005, 47)]
MULT = [(1, 2), (2, 3), (5, 6), (11, 12)]

ALT = ("Four columns, one for each binary digit 1, 0, 1, 1 of 11. In each column two dots on a vertical scale from 0 "
       "to 1019 give the first coordinates of R0 and R1: 72 and 503, then 503 and 310, then 962 and 544, then 1005 "
       "and 47. Under each column the multiples m and m + 1 of P are written.")


@figure("c9-eccp-ladder", size=(4.8, 2.6), aspect="auto", alt=ALT)
def ladder(c):
    c.axes(0, 4.8, 0, 1100, xlabel="", ylabel="u", xticks=(), yticks=(0, 500, 1000), zero="0", over=0.0)
    for i, (b, u0, u1) in enumerate(COLS):
        x = i + 1
        c.segment((x, 0), (x, 1019), color="light", width=style.CTRL)
        c.point((x - 0.08, u0), f"{u0}", pos="left", color="accent")
        c.point((x + 0.08, u1), f"{u1}", pos="right", color="ink")
        c.text((x, -90), f"digit {b}", size="footnotesize")
        c.label((x, -190), f"({MULT[i][0]}P, {MULT[i][1]}P)", size="footnotesize")
    c.point((3.9, 1080), color="accent")
    c.label((3.95, 1080), "R_0", pos="right", size="footnotesize")
    c.point((4.35, 1080), color="ink")
    c.label((4.4, 1080), "R_1", pos="right", size="footnotesize")
