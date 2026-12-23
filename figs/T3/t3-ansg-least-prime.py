"""T3, Chapter 8, fig:ansg-least-prime. The largest of the least primes in the classes prime to q, for 3 <= q <= 300.

The program checks the values of the text and counts the moduli above q log^2 q."""
from math import gcd, log

from _anpt import primes
from mhb.figlib import FULL, figure

P = primes(20000)
WORST = {}
for q in range(3, 301):
    missing = {a for a in range(q) if gcd(a, q) == 1}
    for p in P:
        missing.discard(p % q)
        if not missing:
            WORST[q] = p
            break
assert len(WORST) == 298 and WORST[3] == 7 and WORST[10] == 19 and WORST[100] == 487 and WORST[163] == 4451
f = lambda q: q * log(q) ** 2                                            # noqa: E731
ABOVE = [q for q in WORST if WORST[q] > f(q)]
assert len(ABOVE) == 18 and max(WORST.values()) == WORST[283] == 13033
ALT = ("Points for q from 3 to 300. They spread from near 0 at the left to heights between 1000 and 13000 at the right. "
       "A dashed curve that bends up slightly reaches 9760 at q = 300. Only 18 points lie above it, and the highest one is at q = 283.")


@figure("t3-ansg-least-prime", size=(FULL * 0.95, 2.8), aspect="auto", alt=ALT)
def least_prime(c):
    c.axes(0, 15, 0, 14, xlabel="q", ylabel="", xticks=[2.5, 5, 7.5, 10, 12.5, 15], yticks=[5, 10], over=0.5, zero="0",
           xticklabels=["50", "100", "150", "200", "250", "300"], yticklabels=["5000", r"10\,000"])
    c.points([(q / 20, WORST[q] / 1000) for q in WORST], color="accent", r=1.2)
    c.curve([(q / 20, f(q) / 1000) for q in range(3, 301, 3)], color="ink", dash="dashed", width=1.1)
    c.label((283 / 20, 13.033), "q = 283", pos="left", size="footnotesize", gap=4)
