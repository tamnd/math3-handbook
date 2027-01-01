"""G25, Chapter 5, fig:fnpl-orders. The orders 2 to 40 of finite planes.

A prime power has the plane P2(F_q). The theorem of Bruck and Ryser excludes n = 1 or 2 modulo 4 when n is not a
sum of two squares. The order 10 is excluded by the computer search of Section 5.8. The rest is open.
"""

from mhb.figlib import FULL, figure


def prime_power(n):
    p = next(d for d in range(2, n + 1) if n % d == 0)
    while n % p == 0:
        n //= p
    return n == 1


def two_squares(n):
    return any(round((n - a * a) ** 0.5) ** 2 == n - a * a for a in range(int(n ** 0.5) + 1))


ORDERS = range(2, 41)
PP = [n for n in ORDERS if prime_power(n)]
BR = [n for n in ORDERS if not prime_power(n) and n % 4 in (1, 2) and not two_squares(n)]
OPEN = [n for n in ORDERS if n not in PP and n not in BR and n != 10]
assert BR == [6, 14, 21, 22, 30, 33, 38]
assert OPEN == [12, 15, 18, 20, 24, 26, 28, 34, 35, 36, 39, 40]

ALT = ("Three rows of 13 small squares for the numbers 2 to 14, 15 to 27 and 28 to 40, each with its number below "
       "it. The prime powers are filled squares. The numbers 6, 14, 21, 22, 30, 33 and 38 have a cross. The number "
       "10 has a ring. The numbers 12, 15, 18, 20, 24, 26, 28, 34, 35, 36, 39 and 40 are white squares.")

H = 0.32


@figure("g25-fnpl-orders", size=(FULL * 0.95, 2.0), alt=ALT)
def plot(a):
    for k, n in enumerate(ORDERS):
        cx, cy = k % 13, -1.25 * (k // 13)
        sq = [(cx - H, cy - H), (cx + H, cy - H), (cx + H, cy + H), (cx - H, cy + H)]
        if n in PP:
            a.polygon(sq, fill="accent", color="accent", width=0.6)
        else:
            a.polygon(sq, fill="white", color="muted", width=0.6)
        if n in BR:
            a.segment((cx - H, cy - H), (cx + H, cy + H), color="ink", width=0.8)
            a.segment((cx - H, cy + H), (cx + H, cy - H), color="ink", width=0.8)
        if n == 10:
            a.circle((cx, cy), 0.2, color="ink", width=0.8)
        a.label((cx, cy - H), str(n), pos="below", size="footnotesize", gap=2.0)
