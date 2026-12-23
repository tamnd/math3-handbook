"""G12, Chapter 9, fig:wint-alternating.

The six points w rho with their signs, and the six points w(lambda + rho) for lambda = rho, among the weights of SU(3).

The program checks that the alternating sum of rho is the product of e^(a/2) - e^(-a/2) over the positive roots, and that
the character of the dimension 8 times the first sum is the second sum: 48 terms, of which 42 cancel.
"""

from collections import Counter

import numpy as np

from _wint import RHO, ROOTS, flat, lattice, orbit
from mhb.figlib import FULL, figure


def key(v):
    return tuple(np.round(3 * v).astype(int))


def table(terms):
    c = Counter()
    for m, v in terms:
        c[key(v)] += m
    return {k: m for k, m in c.items() if m}


LEFT, RIGHT = orbit(RHO), orbit(2 * RHO)
prod = [(1, np.zeros(3))]
for a in ROOTS:
    prod = [t for m, v in prod for t in ((m, v + a / 2), (-m, v - a / 2))]
assert table(prod) == table(LEFT)
eight = [(1, s * a) for a in ROOTS for s in (1, -1)] + [(1, np.zeros(3))] * 2
terms = [(m * n, u + v) for m, u in eight for n, v in LEFT]
assert len(terms) == 48 and table(terms) == table(RIGHT)
assert sum(abs(m) for m in table(terms).values()) == 6
R = 3.2
DOTS = [flat(v) for a, b, v in lattice(R)]
ALT = ("Two copies of a triangular lattice with three lines through the center. Left: six marked points around the center "
       "with the signs plus and minus in turn. Right: six marked points twice as far away with the same signs.")


@figure("g12-wint-alternating", size=(0.95 * FULL, 2.7), panels=2, alt=ALT)
def picture(l, r):
    for c, pts, name in ((l, LEFT, r"\rho"), (r, RIGHT, r"\lambda + \rho")):
        for a in ROOTS:
            x, y = flat(a) / np.linalg.norm(a)
            assert all(abs((x * p[0] + y * p[1])) > 1e-9 for p in (flat(v) for _, v in pts))
            c.path([(-y * R, x * R), (y * R, -x * R)], color="muted", width=0.5, layer=1)
        for p in DOTS:
            c.point(p, color="muted", r=0.8)
        for s, v in pts:
            p = flat(v)
            c.point(p, color="accent" if s > 0 else "ink", r=2.4)
            c.label(p, "+" if s > 0 else "-", pos=float(np.degrees(np.arctan2(p[1], p[0]))), gap=5,
                    color="accent" if s > 0 else "ink")
            if np.allclose(v, pts[0][1]) and s > 0:
                c.label(p, name, pos="right", gap=13, size="footnotesize")
    l.caption, r.caption = r"$A_\rho$", r"$A_{\lambda + \rho}$"
