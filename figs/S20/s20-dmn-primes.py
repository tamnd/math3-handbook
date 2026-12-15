"""S20, Chapter 8, fig:dmn-primes (05-dmn-pitfalls.md).

A factor tree: each node that is not prime has two children whose product is the node. 360 -> 8, 45;
8 -> 2, 4; 4 -> 2, 2; 45 -> 5, 9; 9 -> 3, 3. Leaves (primes) sit in dark discs of radius R, inner nodes in light discs; the edges stop at the discs.
"""
import math

from mhb.figlib import figure

R = 0.36


def disc(p, r):
    return [(p[0] + r * math.cos(2 * math.pi * t / 72), p[1] + r * math.sin(2 * math.pi * t / 72)) for t in range(72)]

TREE = {360: (8, 45), 8: (2, 4), 4: (2, 2), 45: (5, 9), 9: (3, 3)}
POS = {"360": (0, 0), "8": (-2, -1), "45": (2, -1), "2a": (-3, -2), "4": (-1, -2), "5": (1, -2), "9": (3, -2),
       "2b": (-1.6, -3), "2c": (-0.4, -3), "3a": (2.4, -3), "3b": (3.6, -3)}
EDGES = [("360", "8"), ("360", "45"), ("8", "2a"), ("8", "4"), ("4", "2b"), ("4", "2c"), ("45", "5"), ("45", "9"),
         ("9", "3a"), ("9", "3b")]


def val(k):
    return int(k.rstrip("abc"))


def prime(m):
    return m > 1 and all(m % d for d in range(2, m))


for a, (b, c) in TREE.items():
    assert a == b * c
leaves = [k for k in POS if not any(e[0] == k for e in EDGES)]
assert all(prime(val(k)) for k in leaves) and sorted(val(k) for k in leaves) == [2, 2, 2, 3, 3, 5]


@figure("s20-dmn-primes", size=(3.4, 2.3), alt="A tree with 360 at the top. It splits into 8 and 45. The 8 splits into 2 and 4, and 4 into 2 and 2. The 45 splits into 5 and 9, and 9 into 3 and 3. The six leaves 2, 2, 2, 5, 3, 3 are primes in dark circles.")
def primes(c):
    for a, b in EDGES:
        (x0, y0), (x1, y1) = POS[a], POS[b]
        d = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / d, (y1 - y0) / d
        c.segment((x0 + R * ux, y0 + R * uy), (x1 - R * ux, y1 - R * uy), color="muted")
    for k, p in POS.items():
        c.region(disc(p, R), color="accent", k=0.4 if k in leaves else 0.9, edge="ink")
        c.label(p, str(val(k)), pos="center", size="footnotesize")
