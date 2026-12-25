"""T2, Chapter 9, fig:cyfd-counts. The number A = N - (p - 2) for the curve x^3 + y^3 = 1 over F_p, p = 1 mod 3, p < 200.

The program counts the points from the number of cube roots of each element, checks |A| < 2 sqrt(p) and A = 1 modulo 3, and
that (4p - A^2)/27 is a square.
"""

import math
from collections import Counter

from mhb.figlib import FULL, figure, tint

PRIMES = [p for p in range(7, 200) if p % 3 == 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))]
DATA = []
for p in PRIMES:
    roots = Counter(pow(x, 3, p) for x in range(p))
    n = sum(r * roots[(1 - t) % p] for t, r in roots.items())
    A = n - (p - 2)
    assert A * A < 4 * p and A % 3 == 1 and (4 * p - A * A) % 27 == 0
    assert math.isqrt((4 * p - A * A) // 27) ** 2 == (4 * p - A * A) // 27
    DATA.append((p, A))
assert DATA[:5] == [(7, 1), (13, -5), (19, 7), (31, 4), (37, -11)] and len(DATA) == 21

ALT = (f"The number A for the {len(DATA)} primes p = 1 modulo 3 from 7 to 199, as points above and below the horizontal axis. "
       "All points are between the two curves 2 sqrt(p) and -2 sqrt(p), and some of them are near the curves.")


@figure("t2-cyfd-counts", size=(FULL, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-14, 216, -33, 33)
    c.segment((0, 0), (207, 0), color="ink", width=0.5)
    c.segment((0, -31), (0, 31), color="ink", width=0.5)
    for x in range(50, 201, 50):
        c.tick((x, 0), length=3)
        c.label((x, -0.6), str(x), pos="below", size="footnotesize", halo=True)
    for y in (-20, -10, 10, 20):
        c.tick((0, y), (1, 0), length=3)
        c.label((-1.5, y), str(y), pos="left", size="footnotesize")
    c.label((207, 0), "p", pos="right", size="footnotesize")
    c.label((2, 31), "A", pos="right", size="footnotesize")
    for s in (1, -1):
        c.curve([(t * t / 100, s * 2 * t / 10) for t in range(0, 142)], color=tint("accent", 0.6), width=1.0)
        c.label((120, s * 2 * math.sqrt(120)), ("" if s > 0 else "-") + r"2\sqrt{p}", pos="above left" if s > 0 else "below left", size="footnotesize")
    for p, A in DATA:
        c.segment((p, 0), (p, A), color="light", width=0.7)
        c.point((p, A), color="accent", r=2.0)
