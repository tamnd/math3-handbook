"""T2, Chapter 8, fig:qfld-cycles. The reduced forms of discriminant 40 and their right neighbors.

The program lists the reduced forms, |sqrt(40) - 2|a|| < b < sqrt(40), computes the right neighbor of each, and checks
that there are two cycles, of the lengths 2 and 6, in which the signs of the first coefficients alternate.
"""

import math

from mhb.figlib import FULL, figure

D = 40
S = math.sqrt(D)
REDUCED = [(a, b, (b * b - D) // (4 * a)) for a in range(-10, 11) if a for b in range(1, 7)
           if (b * b - D) % (4 * a) == 0 and abs(S - 2 * abs(a)) < b < S]
REDUCED = [f for f in REDUCED if math.gcd(*f) == 1]
assert len(REDUCED) == 8


def right(f):
    a, b, c = f
    b1 = next(x for x in range(6, 6 - 2 * abs(c), -1) if (x + b) % (2 * c) == 0)
    g = (c, b1, (b1 * b1 - D) // (4 * c))
    assert g in REDUCED
    return g


def cycle(f):
    out = [f]
    while right(out[-1]) != f:
        out.append(right(out[-1]))
    return out


ONE, TWO = cycle((1, 6, -1)), cycle((2, 4, -3))
assert ONE == [(1, 6, -1), (-1, 6, 1)]
assert TWO == [(2, 4, -3), (-3, 2, 3), (3, 4, -2), (-2, 4, 3), (3, 2, -3), (-3, 4, 2)]
assert all(f[0] * right(f)[0] < 0 for f in REDUCED)

ALT = ("Two closed rings of forms joined by arrows. The left ring has the two forms [1, 6, -1] and [-1, 6, 1]. The right "
       "ring has the six forms [2, 4, -3], [-3, 2, 3], [3, 4, -2], [-2, 4, 3], [3, 2, -3] and [-3, 4, 2].")


@figure("t2-qfld-cycles", size=(FULL, 2.1), alt=ALT)
def plot(c):
    def name(p, f):
        c.label(p, "[%d, %d, %d]" % f, pos="center", color="accent" if f[0] > 0 else "ink")
    # the short cycle
    name((0, 3.6), ONE[0])
    name((0, 0.4), ONE[1])
    for s in (1, -1):
        pts = [(s * 0.55 * math.sin(math.pi * t / 20), s * (1.15 - 2.3 * t / 20) + 2.0) for t in range(21)]
        c.path(pts, arrow="->", color="muted", width=0.9)
    # the long cycle: three forms above, three below
    at = [(3.4, 3.6), (6.8, 3.6), (10.2, 3.6), (10.2, 0.4), (6.8, 0.4), (3.4, 0.4)]
    for k, f in enumerate(TWO):
        p, q = at[k], at[(k + 1) % 6]
        name(p, f)
        if p[1] == q[1]:
            s = 1 if q[0] > p[0] else -1
            c.arrow((p[0] + 0.95 * s, p[1]), (q[0] - 0.95 * s, q[1]), color="muted", width=0.9)
        else:
            s = 1 if q[1] > p[1] else -1
            c.arrow((p[0], p[1] + 0.45 * s), (q[0], q[1] - 0.45 * s), color="muted", width=0.9)
