"""G6, Chapter 10, fig:fuch-klein. The tiling {7, 3} and 24 heptagons that form a surface of genus 3.

Let z be the rotation by 2 pi/7 round 0 and x the half turn round the midpoint of a side of the middle heptagon. They generate
the triangle group of (2, 3, 7), and x -> S, z -> T defines a map onto PSL(2, F_7). Two heptagons g(P) and h(P) can be moved to each
other by the kernel exactly when g and h have images in the same coset of the group of T. The program finds the 24 cosets, takes
the middle heptagon, the 7 next to it and, from the second ring, two orbits of 7 under z, and finds the last two cosets in the third
ring. It checks the counts 1, 7, 14, 2 and that the relation (xz)^3 = 1 holds.
"""

import cmath
import math

from mhb.figlib import FULL, figure

from fuchkit import ONE, S, T, act, angle, edges, geo, key, middle, mul, outline, regular, rotation, xy

P = regular(7, 2 * math.pi / 3)
assert all(abs(angle(P, k) - 2 * math.pi / 3) < 1e-9 for k in range(7))
MID = middle(P[0], P[1])
Z, X = rotation(0j, 2 * math.pi / 7), rotation(MID, math.pi)
XZ = mul(X, Z)
CUBE = mul(XZ, mul(XZ, XZ))
assert abs(CUBE[1]) < 1e-9 and abs(CUBE[2]) < 1e-9


def mod7(m):
    a, b = tuple(x % 7 for x in m), tuple(-x % 7 for x in m)
    return min(a, b)


def coset(m):
    out = []
    for _ in range(7):
        m = mod7(mul(m, T))
        out.append(m)
    return min(out)


# The heptagons g(P): an element g, its image modulo 7, and the ring.
found, ring = {key(0j): (ONE, mod7(ONE), 0)}, [(ONE, mod7(ONE))]
for level in range(1, 6):
    new = []
    for g, m in ring:
        for _ in range(7):
            g, m = mul(g, Z), mod7(mul(m, T))
            h, n = mul(g, X), mod7(mul(m, S))
            centre = act(h, 0j)
            v = [act(h, p) for p in P]
            if key(centre) not in found and max(abs(a - b) for a in v for b in v) > 0.022:
                found[key(centre)] = (h, n, level)
                new.append((h, n))
    ring = new
TILES = {k: ([act(g, p) for p in P], coset(m), level) for k, (g, m, level) in found.items()}
assert len({c for _, c, _ in TILES.values()}) == 24

chosen, used = [], set()


def take(k):
    chosen.append(k)
    used.add(TILES[k][1])


def orbit(k):
    return [key(complex(*k) * cmath.exp(2j * math.pi * j / 7)) for j in range(7)]


near = lambda k: min(TILES, key=lambda q: abs(complex(*q) - complex(*k)))
for level in (0, 1, 2):
    for k in sorted((k for k in TILES if TILES[k][2] == level), key=lambda k: (round(math.hypot(*k), 4), k)):
        o = [near(q) for q in orbit(k)] if level else [k]
        if not {TILES[q][1] for q in o} & used and len({TILES[q][1] for q in o}) == len(o):
            for q in o:
                take(q)
for k in sorted((k for k in TILES if TILES[k][2] == 3), key=lambda k: (round(math.hypot(*k), 4), -k[1])):
    if TILES[k][1] not in used:
        take(k)
COUNT = [sum(TILES[k][2] == level for k in chosen) for level in range(4)]
assert COUNT == [1, 7, 14, 2] and len(used) == 24
assert sum(t[2] == 2 for t in TILES.values()) == 21

ALT = ("The unit disc filled with heptagons whose sides are circular arcs, three at each corner. The heptagon in the middle, the "
       "seven round it, fourteen in the next ring and two further out are shaded, 24 together.")


@figure("g6-fuch-klein", size=(FULL * 0.62, 3.2), alt=ALT)
def plot(c):
    for k in chosen:
        c.region(xy(outline(TILES[k][0])), color="accent", k=(0.55, 0.72, 0.82, 0.72)[TILES[k][2]])
    for p, q in edges([t[0] for t in TILES.values()]):
        c.path(xy(geo(p, q)), color="ink", width=0.7 if min(abs(p), abs(q)) < 0.85 else 0.35)
    c.circle((0, 0), 1, color="ink", width=1.0)
