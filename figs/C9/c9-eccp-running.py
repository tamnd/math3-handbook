"""C9, Chapter 7, fig:eccp-running. The points of the prime curve y^2 = x^3 - 3x + 41 over F_1019.

The program lists the affine points by a search over x and y, and asserts that with the point O there are 1021 of
them, a prime. It marks the point G = (2, 166), its double 2G = (974, 532) and the public key K = 437G = (678, 407)
of the example of Section 7.1, and asserts these three values with its own double and add.
"""

from mhb.figlib import figure, style, tint

p, a, b = 1019, -3, 41
SQ = {}
for y in range(p):
    SQ.setdefault(y * y % p, []).append(y)
PTS = [(x, y) for x in range(p) for y in SQ.get((x ** 3 + a * x + b) % p, [])]
assert len(PTS) + 1 == 1021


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


def mul(k, P):
    R = None
    for bit in bin(k)[2:]:
        R = add(R, R)
        if bit == "1":
            R = add(R, P)
    return R


G = (2, 166)
assert G in PTS and add(G, G) == (974, 532) and mul(437, G) == (678, 407) and mul(1021, G) is None

ALT = ("A square of side 1019 filled with 1020 dots, the points (x, y) of y^2 = x^3 - 3x + 41 modulo 1019. The dots "
       "look scattered at random, but they are symmetric about the dashed line y = 1019/2, since (x, y) and (x, 1019 - y) "
       "are both points. Three points are marked: G = (2, 166), 2G = (974, 532) and K = 437G = (678, 407).")


@figure("c9-eccp-running", size=(3.4, 3.4), aspect="equal", alt=ALT)
def running(c):
    c.view(-150, 1080, -120, 1090)
    c.polygon([(0, 0), (1018, 0), (1018, 1018), (0, 1018)], color=tint("ink", 0.6), width=style.CONSTR)
    c.segment((0, 509.5), (1018, 509.5), color=tint("ink", 0.6), width=style.CONSTR, dash="dashed")
    c.scatter(PTS, color=tint("ink", 0.45), r=0.7)
    for P, name, pos in ((G, "G", "right"), ((974, 532), "2G", "left"), ((678, 407), "K", "right")):
        c.point(P, color="accent", r=1.8)
        c.label(P, name, pos=pos, size="footnotesize", gap=3)
    for v in (0, 509, 1018):
        c.label((v, 0), str(v), pos="below", size="scriptsize", gap=3)
        c.label((0, v), str(v), pos="left", size="scriptsize", gap=3)
    c.label((1018, -60), "x", pos="right", size="footnotesize", gap=2)
    c.label((-60, 1018), "y", pos="above", size="footnotesize", gap=2)
