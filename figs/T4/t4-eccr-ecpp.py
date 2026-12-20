"""T4, Chapter 7, fig:eccr-ecpp.

A certificate of primality for 10^9 + 7 by the Goldwasser-Kilian criterion. Seven boxes, in a snake of two rows,
hold the primes 1000000007, 47620849, 2380373, 1189703, 10631, 197 and 37. The arrow from N to q carries the curve
y^2 = x^3 + ax + 1 with P = (0, 1), given by a, and the cofactor k = m/q.

The method: for each link the program checks that m = kq is the order of P on the curve modulo N (mP = O and kP
affine, computed modulo N), that q exceeds (N^(1/4) + 1)^2, and that every number in the chain is prime by trial
division.
"""

from math import isqrt

from mhb.figlib import FULL, figure

CHAIN = [(1000000007, 3, 21), (47620849, 2, 20), (2380373, 2, 2), (1189703, 4, 112), (10631, 2, 54),
         (197, 1, 6), (37, None, None)]


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def add(P, Q, a, n):
    if P is None:
        return Q
    if Q is None:
        return P
    if P[0] == Q[0] and (P[1] + Q[1]) % n == 0:
        return None
    if P == Q:
        lam = (3 * P[0] * P[0] + a) * pow(2 * P[1], -1, n) % n
    else:
        lam = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, n) % n
    x = (lam * lam - P[0] - Q[0]) % n
    return (x, (lam * (P[0] - x) - P[1]) % n)


def mul(m, P, a, n):
    R = None
    for d in bin(m)[2:]:
        R = add(R, R, a, n)
        if d == "1":
            R = add(R, P, a, n)
    return R


for (N, a, k), (q, _, _) in zip(CHAIN, CHAIN[1:]):
    assert is_prime(N) and is_prime(q)
    assert q > (N ** 0.25 + 1) ** 2
    assert mul(k, (0, 1), a, N) is not None and mul(k * q, (0, 1), a, N) is None
assert is_prime(37)

ALT = ("Seven boxes in two rows joined by arrows. The top row runs left to right: 1000000007, 47620849, 2380373, "
       "1189703; an arrow goes down to 10631, and the bottom row runs right to left: 10631, 197, 37. The arrows "
       "carry a = 3, k = 21; a = 2, k = 20; a = 2, k = 2; a = 4, k = 112; a = 2, k = 54; a = 1, k = 6.")


@figure("t4-eccr-ecpp", size=(FULL, 1.75), aspect="equal", alt=ALT)
def ecpp(c):
    c.view(-0.05, 5.35, -0.3, 1.45)
    w, h, g = 0.95, 0.36, 0.5
    xs = [i * (w + g) for i in range(4)]
    spots = [(x, 1.0) for x in xs] + [(xs[3 - i], 0.0) for i in range(3)]
    for (N, _, _), (x, y) in zip(CHAIN, spots):
        last = N == 37
        if last:
            box = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
            c.region(box, color="accent", k=0.25)
            c.polygon(box, color="muted", width=0.6)
        else:
            c.rounded_rect(x, y, x + w, y + h, 0.06, color="muted", width=0.6)
        c.text((x + w / 2, y + h / 2), f"${N}$", pos="center", size="footnotesize")
    for i, (N, a, k) in enumerate(CHAIN[:-1]):
        (x0, y0), (x1, y1) = spots[i], spots[i + 1]
        if y0 == y1 and x1 > x0:
            p, q, mid = (x0 + w + 0.05, y0 + h / 2), (x1 - 0.05, y1 + h / 2), (x0 + w + g / 2, y0 + h / 2)
        elif y0 == y1:
            p, q, mid = (x0 - 0.05, y0 + h / 2), (x1 + w + 0.05, y1 + h / 2), (x1 + w + g / 2, y0 + h / 2)
        else:
            p, q = (x0 + w / 2, y0 - 0.05), (x1 + w / 2, y1 + h + 0.05)
            c.arrow(p, q, color="muted")
            c.text((x0 + w / 2 - 0.08, (y0 + y1 + h) / 2), rf"$a = {a}$, $k = {k}$", pos="left",
                   size="scriptsize")
            continue
        c.arrow(p, q, color="muted")
        c.text((mid[0], mid[1] + 0.08), f"$a = {a}$", pos="above", size="scriptsize")
        c.text((mid[0], mid[1] - 0.08), f"$k = {k}$", pos="below", size="scriptsize")
