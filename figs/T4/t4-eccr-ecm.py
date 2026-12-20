"""T4, Chapter 7, fig:eccr-ecm.

Lenstra's method on n = 455839 with y^2 = x^3 + 5x - 5 and P = (1, 1). Six boxes in two rows hold 2!P, ..., 7!P
modulo n. A third row shows the step from 7!P to 8!P = 8(7!P), three doublings: their denominators 2y are 351213 and
364189, which are units, and 315074, whose gcd with n is 599. The last box is filled.

The method: the program runs double-and-add modulo n with the honest rule of the chapter, computing each gcd, and
checks that no denominator before the last shares a factor with n, that the last is 315074 with gcd 599, and that
455839 = 599 * 761. It also checks that P has order 640 modulo 599 and 777 modulo 761.
"""

from math import gcd

from mhb.figlib import FULL, figure

N, A = 455839, 5
B = (1 - 1 - A) % N
assert (1 - (1 + A + B)) % N == 0


class Split(Exception):
    pass


def add(P, Q, m, log=None):
    if P is None:
        return Q
    if Q is None:
        return P
    if P[0] == Q[0] and (P[1] + Q[1]) % m == 0:
        return None
    if P[0] == Q[0]:
        num, den = 3 * P[0] * P[0] + A, P[1] + Q[1]
    else:
        num, den = Q[1] - P[1], Q[0] - P[0]
    den %= m
    if log is not None:
        log.append(den)
    if gcd(den, m) != 1:
        raise Split(den)
    lam = num * pow(den, -1, m) % m
    x = (lam * lam - P[0] - Q[0]) % m
    return (x, (lam * (P[0] - x) - P[1]) % m)


def mul(k, P, m, log=None):
    R = P
    for d in bin(k)[3:]:
        R = add(R, R, m, log)
        if d == "1":
            R = add(R, P, m, log)
    return R


FACT, Q = [], (1, 1)
for k in range(2, 8):
    Q = mul(k, Q, N)
    FACT.append((k, Q))
LOG = []
try:
    mul(8, Q, N, LOG)
    raise AssertionError("no split at 8")
except Split as e:
    assert e.args[0] == 315074
assert LOG == [351213, 364189, 315074]
assert gcd(351213, N) == 1 and gcd(364189, N) == 1 and gcd(315074, N) == 599 and 599 * 761 == N
assert FACT[0][1] == (14, 455786) and FACT[-1][1] == (70028, 403526)


def order(p):
    R, k = (1, 1), 1
    while R is not None:
        R, k = add(R, (1, 1), p), k + 1
    return k


assert order(599) == 640 and order(761) == 777

ALT = ("Two rows of three boxes: 2!P = (14, 455786), 3!P = (179685, 427131), 4!P = (67658, 34840), "
       "5!P = (129563, 249834), 6!P = (422839, 402728) and 7!P = (70028, 403526). A third row of three boxes "
       "joined by arrows, labelled 8!P = 8(7!P): the denominators of the three doublings, 351213, 364189 and "
       "315074. The last box is filled and reads gcd(315074, 455839) = 599.")


@figure("t4-eccr-ecm", size=(FULL, 1.95), aspect="equal", alt=ALT)
def ecm(c):
    c.view(-0.3, 14.3, -2.7, 2.6)
    w, h = 4.2, 0.9
    for i, (k, (x, y)) in enumerate(FACT):
        row, col = divmod(i, 3)
        x0, y0 = col * 4.8, 1.4 - 1.25 * row
        c.rounded_rect(x0, y0, x0 + w, y0 + h, 0.12, color="muted", width=0.6)
        c.text((x0 + w / 2, y0 + h / 2), rf"${k}!P = ({x}, {y})$", pos="center", size="footnotesize")
    c.text((0.0, -0.75), r"$8!P = 8(7!P)$: denominators of the three doublings", pos="right",
           size="footnotesize", color="muted")
    for j, d in enumerate(LOG):
        x0, y0 = j * 4.8, -2.4
        box = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
        last = j == len(LOG) - 1
        if last:
            c.region(box, color="accent", k=0.25)
        c.polygon(box, color="muted", width=0.6)
        words = rf"$\gcd({d}, n) = 599$" if last else rf"${d}$, a unit"
        c.text((x0 + w / 2, y0 + h / 2), words, pos="center", size="footnotesize")
        if j:
            c.arrow((x0 - 0.55, y0 + h / 2), (x0 - 0.05, y0 + h / 2), color="muted")
