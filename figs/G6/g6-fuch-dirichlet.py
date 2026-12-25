"""G6, Chapter 10, fig:fuch-dirichlet. Two Dirichlet domains of the octagon group in the disc.

The sides of the regular octagon with the angles pi/4 are paired by the word a b a^-1 b^-1 c d c^-1 d^-1. The group elements are
the words that move 0 by less than 8.5. In the coordinate k = 2z/(1 + |z|^2) a bisector is a straight line, so the domain is a
polygon that is cut out by lines. (a) The centre 0 gives the octagon. (b) The centre 0.3 + 0.12i. The program checks that the area
(n - 2) pi - (sum of the angles) is 4 pi in both cases, and prints nothing. The thin curves are the bisectors that carry the sides.
"""

import math

from mhb.figlib import FULL, figure

from fuchkit import ONE, act, angle, dist, geo, inv, key, moving, mul, outline, regular, xy

P = regular(8, math.pi / 4)
PAIRS = []
for i, j in ((0, 2), (1, 3), (4, 6), (5, 7)):
    g = moving(P[i], P[(i + 1) % 8], P[(j + 1) % 8], P[j])
    assert dist(act(g, 0j), 0j) > 2 * dist(0j, P[0]) * 0.99 or abs(act(g, 0j)) > abs(P[0])
    PAIRS += [g, inv(g)]
GROUP, todo, seen = [ONE], [ONE], {key(0j)}
while todo:
    new = []
    for g in todo:
        for s in PAIRS:
            h = mul(g, s)
            z = act(h, 0j)
            if key(z) not in seen and dist(z, 0j) < 8.5:
                seen.add(key(z))
                new.append(h)
    GROUP += new
    todo = new


def lift(z):
    d = 1 - abs(z) ** 2
    return (1 + abs(z) ** 2) / d, 2 * z / d


def dirichlet(p):
    """The vertices of the domain with the centre p in the disc, and the ends of the bisectors that carry its sides."""
    t0, x0 = lift(p)
    poly = [2 * complex(a, b) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    lines = []
    for g in GROUP[1:]:
        t, x = lift(act(g, p))
        n, c = x - x0, t - t0
        f = lambda k: (k * n.conjugate()).real - c
        out = []
        for i in range(len(poly)):
            u, v = poly[i], poly[(i + 1) % len(poly)]
            if f(u) <= 1e-9:
                out.append(u)
            if (f(u) < -1e-9 and f(v) > 1e-9) or (f(u) > 1e-9 and f(v) < -1e-9):
                out.append(u + (v - u) * f(u) / (f(u) - f(v)))
        poly = out
        lines.append((n, c))
    assert all(abs(k) < 1 for k in poly)
    ends = []
    for n, c in lines:
        if sum(abs((k * n.conjugate()).real - c) < 1e-7 * abs(n) for k in poly) == 2:
            foot, h = c * n / abs(n) ** 2, math.sqrt(1 - c * c / abs(n) ** 2)
            ends.append((foot + 1j * h * n / abs(n), foot - 1j * h * n / abs(n)))
    vs = [k / (1 + math.sqrt(1 - abs(k) ** 2)) for k in poly]
    assert len(ends) == len(vs)
    assert abs((len(vs) - 2) * math.pi - sum(angle(vs, i) for i in range(len(vs))) - 4 * math.pi) < 1e-6
    return vs, ends


CENTRES = (0j, 0.3 + 0.12j)
D = [dirichlet(p) for p in CENTRES]
assert len(D[0][0]) == 8 and len(D[1][0]) > 8

ALT = (f"Two unit discs. (a) A shaded regular octagon with circular sides round the centre p, and points outside of it. (b) The "
       f"centre p is moved to the right. The shaded polygon has {len(D[1][0])} sides of different lengths. In both, thin arcs continue "
       "the sides up to the unit circle.")


@figure("g6-fuch-dirichlet", size=(FULL * 0.95, 2.75), panels=2, alt=ALT)
def plot(a, b):
    for c, p, (vs, ends) in zip((a, b), CENTRES, D):
        c.region(xy(outline(vs)), color="accent", k=0.75)
        for u, v in ends:
            c.path(xy(geo(u, v)), color="muted", width=0.45)
        c.path(xy(outline(vs)), color="accent", width=1.3, closed=True)
        c.circle((0, 0), 1, color="ink", width=1.0)
        for g in GROUP:
            z = act(g, p)
            if abs(z) < 0.985:
                c.point((z.real, z.imag), r=1.7 if g is ONE else 1.0)
        c.label((p.real, p.imag), "p", pos="right", size="footnotesize", gap=4)
