"""F10, Chapter 3, fig:shfs-orbits. The seven orbits of Sym(N_{>0}) on the pairs ((a, b), (c, d)) with a != b and
c != d.

An orbit is fixed by the pattern of equalities between a, b, c, d: a permutation keeps it, and two quadruples with the
same pattern differ by a permutation. Since a != b and c != d, the only equalities that can hold are a = c, a = d,
b = c and b = d, and at most two of them, one for a and one for b. The program lists the seven patterns with a
representative of each, and checks them with the symmetric group on {1, ..., 5}: it acts on the 400 such quadruples
with entries in {1, ..., 5} in exactly seven orbits, one through each representative. The size of the fixed set
A = {a, b, c, d} is 4, 3 or 2.
"""

from itertools import permutations, product

import numpy as np

from mhb.figlib import FULL, figure

REPS = [((1, 2), (3, 4)), ((1, 2), (1, 3)), ((1, 2), (3, 1)), ((1, 2), (2, 3)), ((1, 2), (3, 2)),
        ((1, 2), (1, 2)), ((1, 2), (2, 1))]


def pattern(q):
    (a, b), (c, d) = q
    return (a == c, a == d, b == c, b == d)


assert len({pattern(r) for r in REPS}) == 7
QUADS = [((a, b), (c, d)) for a, b, c, d in product(range(1, 6), repeat=4) if a != b and c != d]
assert len(QUADS) == 400
PATTERNS = {pattern(q) for q in QUADS}
assert PATTERNS == {pattern(r) for r in REPS}

orbits, seen = [], set()
for q in QUADS:
    if q in seen:
        continue
    orb = set()
    for s in permutations(range(1, 6)):
        g = dict(zip(range(1, 6), s))
        orb.add(((g[q[0][0]], g[q[0][1]]), (g[q[1][0]], g[q[1][1]])))
    orbits.append(orb)
    seen |= orb
assert len(orbits) == 7
for r in REPS:
    assert sum(r in orb for orb in orbits) == 1
    assert next(orb for orb in orbits if r in orb) == {q for q in QUADS if pattern(q) == pattern(r)}
SIZES = [len({x for pair in r for x in pair}) for r in REPS]
assert SIZES == [4, 3, 3, 3, 3, 2, 2]

ALT = ("Seven small panels in two rows. Each shows two, three or four numbered points in a row, an arrow above the "
       "row from a to b, and an arrow below the row from c to d, for the representatives (1, 2) and (3, 4); (1, 2) "
       "and (1, 3); (1, 2) and (3, 1); (1, 2) and (2, 3); (1, 2) and (3, 2); (1, 2) and (1, 2); (1, 2) and (2, 1).")

NODE = 0.29


def bend(c, a, b, up, color):
    """An arrow from the node a to the node b, as an arc above (up) or below the row."""
    p, q = np.array([a - 1.0, 0.0]), np.array([b - 1.0, 0.0])
    h = (0.42 + 0.12 * abs(b - a)) * (1 if up else -1)
    mid = (p + q) / 2 + np.array([0.0, 2 * h])
    t = np.linspace(0, 1, 80)
    pts = np.outer((1 - t) ** 2, p) + np.outer(2 * t * (1 - t), mid) + np.outer(t ** 2, q)
    keep = [x for x in pts if np.linalg.norm(x - p) > NODE + 0.05 and np.linalg.norm(x - q) > NODE + 0.05]
    c.path(keep, color=color, width=1.0, arrow="->")


@figure("f10-shfs-orbits", size=(FULL, 2.3), panels=7, cols=4, alt=ALT)
def orbits_fig(*cs):
    for c, r, k in zip(cs, REPS, SIZES):
        c.view(-0.45, 3.45, -0.95, 0.95)
        for x in range(1, k + 1):
            c.circle((x - 1.0, 0.0), NODE, color="ink", width=0.5)
            c.label((x - 1.0, 0.0), str(x), pos="center", size="footnotesize")
        (a, b), (cc, d) = r
        bend(c, a, b, True, "series1")
        bend(c, cc, d, False, "series2")
        c.caption = f"$({a}, {b}), ({cc}, {d})$; $\\lvert A \\rvert = {k}$"
