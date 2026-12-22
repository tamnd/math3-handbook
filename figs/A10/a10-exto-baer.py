"""A10, Chapter 5, fig:exto-baer. The Baer sum of E_1 with E_1, for Z/3 by Z/3.

A pair over a in A is (a e + b u, a e' + b' u). It stands in block a, in column (b + b') mod 3 and row b'. The relation
(i x, -i' x) keeps the block and the column. The program adds (e, e') three times.
"""

from mhb.figlib import FULL, figure

P, K1, K2 = 3, 1, 1


def step(v):
    """Add (e, e') to the pair v = (a, b, b')."""
    a, b, c = v
    return (a + 1, b, c) if a + 1 < P else (0, (b + K1) % P, (c + K2) % P)


def place(v):
    a, b, c = v
    return a, (b + c) % P, c


for a in range(P):
    for b in range(P):
        for c in range(P):
            assert all(place((a, (b + x) % P, (c - x) % P))[:2] == place((a, b, c))[:2] for x in range(P))
walk = [(0, 0, 0)]
for _ in range(P):
    walk.append(step(walk[-1]))
assert walk[-1] == (0, 1, 1) and place(walk[-1])[:2] == (0, 2) == place((0, 2, 0))[:2]

ALT = ("Three blocks for a = 0, 1, 2. Each block has nine points on three vertical colored lines. Black arrows go "
       "from (0, 0) in the first block to (e, e') in the second and to (2e, 2e') in the third block, and then back "
       "to the point (u, u) on the third line of the first block. The point (2u, 0) is on the same line.")
GAP, DX, DY = 4.1, 1.0, 0.8


def xy(v):
    a, s, r = place(v)
    return a * GAP + s * DX, -r * DY


@figure("a10-exto-baer", size=(FULL, 2.7), alt=ALT)
def baer(c):
    for a in range(P):
        for s in range(P):
            x = a * GAP + s * DX
            c.segment((x, 0.12), (x, -2 * DY - 0.12), color="accent", width=1.2)
            for r in range(P):
                c.point((x, -r * DY), color="ink")
        c.label((a * GAP + DX, -4 * DY), f"a = {a}", pos="center", color="muted")
    for v, w in zip(walk[:2], walk[1:3]):
        (x0, y0), (x1, y1) = xy(v), xy(w)
        n = 24
        c.path([(x0 + 0.08 + (x1 - x0 - 0.16) * t / n, 0.1 + 0.62 * 4 * (t / n) * (1 - t / n)) for t in range(n + 1)],
               width=0.9, arrow="->")
    (x0, y0), (x1, y1) = xy(walk[2]), xy(walk[3])
    n, p0, p1, p2 = 40, (x0 - 0.1, y0 - 0.12), (x0 - 1.6, -4.3), (x1 + 0.12, y1 - 0.1)
    c.path([tuple((1 - t / n) ** 2 * a + 2 * t / n * (1 - t / n) * b + (t / n) ** 2 * d for a, b, d in zip(p0, p1, p2))
            for t in range(n + 1)], width=0.9, arrow="->")
    c.label(xy((0, 0, 0)), "(0, 0)", pos="left", size="small")
    c.label(xy(walk[1]), "(e, e')", pos="left", size="small")
    c.label(xy(walk[2]), "(2e, 2e')", pos="left", size="small")
    c.label(xy(walk[3]), "(u, u)", pos="left", size="scriptsize", halo=True)
    c.label(xy((0, 2, 0)), "(2u, 0)", pos="right", size="small")
