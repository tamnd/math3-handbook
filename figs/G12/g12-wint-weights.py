"""G12, Chapter 9, fig:wint-weights.

The weights of V(1, 1), V(3, 0) and V(2, 2) of SU(3) with their multiplicities.

The program finds the multiplicities by counting the patterns with the top row (a + b, b, 0), and checks their sums 8, 10
and 27, the symmetry under the Weyl group and the product with the alternating sum of rho.
"""

from collections import Counter

import numpy as np

from _wint import PERM, RHO, W1, W2, flat, orbit
from mhb.figlib import FULL, figure


def weights(a, b):
    top, out = (a + b, b, 0), Counter()
    for p in range(b, a + b + 1):
        for q in range(0, b + 1):
            for m in range(q, p + 1):
                out[(m, p + q - m, sum(top) - p - q)] += 1
    return out


def plane(mu):
    v = np.array(mu, float)
    return v - v.mean()


DATA = []
for (a, b), dim in (((1, 1), 8), ((3, 0), 10), ((2, 2), 27)):
    ch = weights(a, b)
    assert sum(ch.values()) == dim and np.allclose(plane((a + b, b, 0)), a * W1 + b * W2)
    assert all(ch[tuple(mu[i] for i in p)] == m for mu, m in ch.items() for p in PERM)
    total = Counter()
    for mu, m in ch.items():
        for s, v in orbit(RHO):
            total[tuple(np.round(3 * (plane(mu) + v)).astype(int))] += s * m
    want = Counter({tuple(np.round(3 * v).astype(int)): s for s, v in orbit(a * W1 + b * W2 + RHO)})
    assert {k: m for k, m in total.items() if m} == dict(want)
    DATA.append((f"$V({a}, {b})$, dimension {dim}", (a + b, b, 0), ch))
ALT = ("Three patterns of dots with numbers. The first is a hexagon with 1 at its corners and 2 in the middle. The second is a "
       "triangle of ten dots with 1 everywhere. The third is a hexagon with 1 outside, then 2, and 3 in the middle.")


@figure("g12-wint-weights", size=(FULL, 2.4), panels=3, alt=ALT)
def picture(*cs):
    for c, (name, top, ch) in zip(cs, DATA):
        for mu, m in ch.items():
            p, high = flat(plane(mu)), mu == top
            c.point(p, color="accent" if high else "ink", r=2.4 if high else 1.6)
            c.label(p, str(m), pos="above right", gap=2.5, size="footnotesize", color="accent" if high else "ink")
        c.caption = name
