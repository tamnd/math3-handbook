"""S4, Chapter 9, fig:prime-sieve-steps. The sieve on the numbers 1 to 30, in four steps. (a) Cross out 1, ring 2
and cross out the other multiples of 2. (b) Ring 3 and cross out its multiples that are left. (c) Ring 5 and cross
out 25. (d) The numbers that are left are the primes up to 30, tinted.

Method: the steps keep a set of crossed numbers; each step adds the multiples of 2, 3 or 5 from 2 x k on; the code
checks that the numbers left at the end are primes(30).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_prime import LIGHT, cross, primes  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

TOP = 30
P = primes(TOP)
STEPS = []
out = {1}
ring = []
for k in (2, 3, 5):
    out = out | set(range(2 * k, TOP + 1, k))
    ring = ring + [k]
    STEPS.append((set(out), list(ring)))
assert sorted(set(range(1, TOP + 1)) - STEPS[-1][0]) == P == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
CELL = 0.5


def grid(c, crossed, ringed, done=False):
    for n in range(1, TOP + 1):
        i, j = divmod(n - 1, 10)
        x, y = j * CELL, -i * CELL
        fill = LIGHT if done and n in P else None
        c.polygon([(x, y - CELL), (x + CELL, y - CELL), (x + CELL, y), (x, y)], color="ink", width=0.4, fill=fill)
        p = (x + CELL / 2, y - CELL / 2)
        c.label(p, str(n), pos="center", size="scriptsize")
        if n in crossed:
            cross(c, p, CELL)
        if n in ringed:
            c.circle(p, CELL * 0.4, color="accent", width=0.8)


@figure("s4-prime-sieve-steps", size=(FULL, 2.4), panels=4, cols=2, alt="Four grids of the numbers 1 to 30. In the first, 1 and the multiples of 2 after 2 are crossed out, and 2 is ringed. In the second, 3 is ringed and its multiples are crossed out too. In the third, 5 is ringed and 25 is crossed out. In the fourth, the numbers left are tinted: 2, 3, 5, 7, 11, 13, 17, 19, 23 and 29.")
def steps(a, b, c, d):
    for k, (panel, name) in enumerate(zip((a, b, c), ("multiples of 2", "multiples of 3", "multiples of 5"))):
        kid(panel, "normalsize")
        grid(panel, *STEPS[k])
        panel.caption = name
    kid(d, "normalsize")
    grid(d, STEPS[-1][0], [], done=True)
    d.caption = "the primes up to 30"
