"""D5, Chapter 8, fig:bwd-euclid. The degrees in Euclid's algorithm for a word of RS_32[31, 15] with 6 errors, t = 8.

The program works in F_32 with alpha^5 = alpha^2 + 1. It takes 6 random errors (seed 1), runs Euclid's algorithm on x^16
and S(x) to the first remainder of degree less than 8, and checks that t_i is a multiple of the locator.
"""

import random

from mhb.figlib import FULL, figure, tint

T = 8
EXP = [1]
for _ in range(30):
    a = EXP[-1] << 1
    EXP.append(a ^ 0b100101 if a & 32 else a)
LOG = {a: e for e, a in enumerate(EXP)}
assert len(LOG) == 31


def mul(a, b):
    return EXP[(LOG[a] + LOG[b]) % 31] if a and b else 0


def trim(p):
    while p and p[-1] == 0:
        p = p[:-1]
    return p


def times(a, b):
    r = [0] * (len(a) + len(b))
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            r[i + j] ^= mul(u, v)
    return trim(r)


def add(a, b):
    n = max(len(a), len(b))
    return trim([u ^ v for u, v in zip(a + [0] * (n - len(a)), b + [0] * (n - len(b)))])


def divide(a, b):
    q, inv = [0] * max(len(a) - len(b) + 1, 0), EXP[-LOG[b[-1]] % 31]
    while len(a) >= len(b):
        k, u = len(a) - len(b), mul(a[-1], inv)
        q[k] = u
        a = add(a, [0] * k + [mul(u, v) for v in b])
    return trim(q), a


rng = random.Random(1)
ERR = {i: rng.randrange(1, 32) for i in rng.sample(range(31), 6)}
S = [0] * (2 * T)
LOCATOR = [1]
for i, v in ERR.items():
    LOCATOR = times(LOCATOR, [1, EXP[i]])
    for j in range(2 * T):
        S[j] ^= mul(v, EXP[i * (j + 1) % 31])
R, U = [[0] * (2 * T) + [1], trim(S)], [[], [1]]
while len(R[-1]) > T:
    q, r = divide(R[-2], R[-1])
    R.append(r)
    U.append(add(U[-2], times(q, U[-1])))
assert U[-1] == [mul(U[-1][0], a) for a in LOCATOR]
DR, DU = [len(r) - 1 for r in R], [len(u) - 1 for u in U]
assert DU[-1] == 6 and DR[-1] < T <= DR[-2] and all(DU[i] == 2 * T - DR[i - 1] for i in range(1, len(R)))

ALT = (f"Pairs of bars for i = 0 to {len(R) - 1}. The degrees of the remainders are {', '.join(map(str, DR))}. The degrees "
       f"of t i, from i = 1, are {', '.join(map(str, DU[1:]))}. A dashed line at height 8 lies above the last remainder.")


@figure("d5-bwd-euclid", size=(FULL, 2.7), aspect="auto", alt=ALT)
def draw(c):
    m = len(R)
    c.segment((-0.6, 0), (m - 0.4, 0), color="ink", width=0.7)
    for y in range(0, 17, 4):
        c.label((-0.7, y), str(y), pos="left", size="scriptsize", color="muted")
    for i in range(m):
        for x, h, tone in ((i - 0.34, DR[i], tint("accent", 0.35)), (i + 0.02, DU[i], "light")):
            if h > 0:
                c.polygon([(x, 0), (x + 0.32, 0), (x + 0.32, h), (x, h)], color="ink", width=0.5, fill=tone)
            if h >= 0:
                c.label((x + 0.16, h), str(h), pos="above", size="scriptsize")
        c.label((i, -0.2), f"i = {i}", pos="below", size="footnotesize")
    c.segment((-0.6, T), (m - 0.4, T), color="ink", width=0.8, dash="dashed")
    c.label((m - 0.35, T), "t = 8", pos="right", size="footnotesize")
