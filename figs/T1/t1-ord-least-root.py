"""T1, Chapter 2, fig:ord-least-root. The least primitive root of each prime p < 1000.

A point over each prime p has the height g(p), the least primitive root modulo p. Most points lie at 2, 3, 5 or 6;
the largest value below 1000 is g(409) = 21. The program computes the least roots by the test of the chapter and
checks these facts.
"""

from mhb.figlib import FULL, figure, tint

PMAX = 1000
PRIMES = [p for p in range(3, PMAX) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def least_root(p):
    n, qs, q = p - 1, [], 2
    while n > 1:
        if n % q == 0:
            qs.append(q)
            while n % q == 0:
                n //= q
        q += 1
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // r, p) != 1 for r in qs))


G = {p: least_root(p) for p in PRIMES}
assert max(G.values()) == 21 and G[409] == 21
assert sum(1 for p in PRIMES if G[p] == 2) > 60

ALT = ("A scatter plot over the primes p from 3 to 997. Each point has the height of the least primitive root modulo "
       "p. Most points lie at 2, 3, 5 or 6; a few lie higher, the highest at 21 for p = 409.")


@figure("t1-ord-least-root", size=(FULL, 1.9), alt=ALT)
def plot(c):
    sx, sy = 6.0 / PMAX, 0.065
    for v in (2, 5, 10, 15, 20):
        c.segment((0, v * sy), (PMAX * sx, v * sy), color="light", width=0.4)
        c.label((-0.05, v * sy), str(v), pos="left", size="scriptsize")
    for p, g in G.items():
        c.point((p * sx, g * sy), color="series2" if g == 21 else "series1", r=1.0 if g != 21 else 1.6)
    c.segment((0, 0), (PMAX * sx, 0), color="ink", width=0.5)
    for n in (0, 200, 400, 600, 800, 1000):
        c.label((n * sx, 0), str(n), pos="below", size="scriptsize")
    c.label((409 * sx + 0.05, 21 * sy), r"g(409) = 21", pos="right", size="scriptsize", color="series2")
    c.text((PMAX * sx / 2, -0.42), r"$p$", pos="center", size="footnotesize")
