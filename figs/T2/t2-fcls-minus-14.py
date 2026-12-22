"""T2, Chapter 6, fig:fcls-minus-14. The cyclic class group of order 4 of Q(sqrt -14).

An ideal without a rational factor is Z a + Z (b + s) with a | b^2 + 14. The program sorts the primes of norm at most 7
by the first power of p3 that makes the product principal, and checks that p3 has the order 4.
"""

import math

from mhb.figlib import WIDE, figure

D = 14


def mul(u, v):
    return u[0] * v[0] - D * u[1] * v[1], u[0] * v[1] + u[1] * v[0]


def product(I, J):
    """Generators of the product of two ideals given by generators."""
    return [mul(u, v) for u in I for v in J]


def norm(I):                                           # the index of the lattice that is spanned by I
    dets = [abs(u[0] * v[1] - u[1] * v[0]) for u in I for v in I]
    return math.gcd(*dets)


def principal(I):
    n = norm(I)
    for y in range(math.isqrt(n // D) + 1):
        x = math.isqrt(n - D * y * y)
        if x * x + D * y * y == n:
            for g in ((x, y), (x, -y)):                # I = (g) when g' u is divisible by n for all u in I
                if all(t % n == 0 for u in I for t in mul((g[0], -g[1]), u)):
                    return True
    return False


def ideal(a, b):
    return [(a, 0), (0, a), (b, 1), mul((b, 1), (0, 1))]


P3 = ideal(3, 1)
POWERS = [[(1, 0), (0, 1)]]
for _ in range(8):
    POWERS.append(product(POWERS[-1], P3))
assert [norm(I) for I in POWERS[:5]] == [1, 3, 9, 27, 81]
assert [principal(I) for I in POWERS[:5]] == [True, False, False, False, True]


def cls(I):
    return next(-k % 4 for k in range(4) if principal(product(I, POWERS[k])))


PRIMES = {r"\mathfrak{p}_2": (2, 0), r"\mathfrak{p}_3": (3, 1), r"\mathfrak{p}_3'": (3, 2),
          r"\mathfrak{p}_5": (5, 1), r"\mathfrak{p}_5'": (5, 4), r"\mathfrak{p}_7": (7, 0)}
SORTED = {k: [n for n, (a, b) in PRIMES.items() if cls(ideal(a, b)) == k] for k in range(4)}
assert SORTED == {0: [], 1: [r"\mathfrak{p}_3", r"\mathfrak{p}_5'"], 2: [r"\mathfrak{p}_2", r"\mathfrak{p}_7"],
                  3: [r"\mathfrak{p}_3'", r"\mathfrak{p}_5"]}

ALT = ("Four circles at the corners of a square, joined by four arrows in one direction. At the left bottom is the class "
       "1 with the fourth power of p3. Then follow c with p3 and the conjugate of p5, c^2 with the powers 2 and 6 of p3 "
       "and with p2 and p7, and c^3 with the powers 3 and 7 and with the conjugate of p3 and p5.")
AT = {0: (0, 0), 1: (0, 2), 2: (2.6, 2), 3: (2.6, 0)}
NAME = ("1", "c", "c^2", "c^3")
R = 0.33


@figure("t2-fcls-minus-14", size=(3.5, 2.0), alt=ALT)
def plot(c):
    for k in range(4):
        p, q = AT[k], AT[(k + 1) % 4]
        d = math.dist(p, q)
        t = (R + 0.08) / d
        c.arrow((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])),
                (q[0] - t * (q[0] - p[0]), q[1] - t * (q[1] - p[1])), color="ink")
        c.circle(p, R, color="accent", fill="white", width=1.0)
        c.label(p, NAME[k], pos="center")
        side, x = ("left", p[0] - R - 0.08) if k in (0, 1) else ("right", p[0] + R + 0.08)
        powers = (r"\mathcal{O}_K, \mathfrak{p}_3^4" if k == 0
                  else r"\mathfrak{p}_3, \mathfrak{p}_3^5" if k == 1
                  else rf"\mathfrak{{p}}_3^{k}, \mathfrak{{p}}_3^{k + 4}")
        rest = [n for n in SORTED[k] if n != r"\mathfrak{p}_3"]
        c.label((x, p[1] + (0.21 if rest else 0)), powers, pos=side, size="footnotesize")
        if rest:
            c.label((x, p[1] - 0.21), ", ".join(rest), pos=side, size="footnotesize", color="accent")
    c.label((1.3, 2), r"\cdot\, c", pos="above", size="footnotesize", color="muted")
