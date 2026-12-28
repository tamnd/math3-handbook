"""A15, Chapter 11, fig:cfsg-opening. The 56 nonabelian simple groups of order below 1000000 on a logarithmic scale.

The program computes the orders from the formulas and counts them: 5 + 46 + 5 = 56."""

from math import factorial, gcd, log10

from mhb.figlib import figure

LIMIT = 10 ** 6


def prime_power(q):
    p = next(d for d in range(2, q + 1) if q % d == 0)
    while q % p == 0:
        q //= p
    return q == 1


Q = [q for q in range(2, 200) if prime_power(q)]
alternating = [factorial(n) // 2 for n in range(5, 13) if factorial(n) // 2 < LIMIT]
matrix = [q * (q * q - 1) // gcd(2, q - 1) for q in Q if q not in (2, 3, 4, 5, 9)]
matrix += [q ** 3 * (q ** 2 - 1) * (q ** 3 - 1) // gcd(3, q - 1) for q in Q if q > 2]
matrix += [q ** 3 * (q ** 2 - 1) * (q ** 3 + 1) // gcd(3, q + 1) for q in Q if q > 2]
matrix += [q ** 4 * (q ** 2 - 1) * (q ** 4 - 1) // gcd(2, q - 1) for q in Q if q > 2]
matrix += [q ** 2 * (q ** 2 + 1) * (q - 1) for q in (8, 32)]
matrix = sorted(n for n in matrix if n < LIMIT)
others = [7920, 95040, 175560, 443520, 604800]
assert alternating == [60, 360, 2520, 20160, 181440] and len(matrix) == 46
assert len(set(alternating) | set(matrix) | set(others)) == 55 and set(alternating) & set(matrix) == {20160}

ALT = ("Three rows of dots over a horizontal line with a logarithmic scale and marks at 100, 1000, 10000, 100000 and 1000000. "
       "The upper row, alternating, has five dots with the names A_5 to A_9. The middle row, matrices, has 46 dots, which "
       "stand close together at the right. The lower row, others, has five dots with the numbers 7920, 95040, 175560, 443520 "
       "and 604800. A dashed vertical line at 20160 joins the dot of A_8 with a dot in the middle row, which has the name "
       "PSL_3(4).")


def x(n):
    return 0.95 + 0.95 * (log10(n) - log10(50))


@figure("a15-cfsg-opening", size=(5.35, 1.95), alt=ALT)
def opening(c):
    c.view(0, 5.23, 0, 1.83)
    top, middle, low, axis = 1.5, 1.08, 0.66, 0.24
    for y, name in ((top, "alternating"), (middle, "matrices"), (low, "others")):
        c.text((0.0, y), name, pos="right", size="footnotesize", gap=0)
        c.segment((x(50), y), (x(LIMIT), y), color="light", width=0.6)
    c.segment((x(20160), top), (x(20160), middle), color="muted", width=0.7, dash="dashed")
    for k, n in enumerate(alternating):
        c.point((x(n), top), f"A_{k + 5}", pos="above", size="footnotesize")
    for n in matrix:
        c.point((x(n), middle), r=1.3)
    c.text((x(20160), middle), r"$\mathrm{PSL}_3(4)$", pos="below", size="footnotesize", gap=4)
    for k, n in enumerate(others):
        c.point((x(n), low), color="accent")
        c.text((x(n), low), str(n), pos="above" if k in (0, 1, 3) else "below", size="footnotesize", color="accent", gap=3.5)
    c.arrow((x(50), axis), (x(LIMIT) + 0.15, axis), width=0.6)
    for e in range(2, 7):
        c.tick((x(10 ** e), axis))
        c.text((x(10 ** e), axis), f"$10^{e}$", pos="below", size="footnotesize", gap=3.5)
