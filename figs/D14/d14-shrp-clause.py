"""D14, Chapter 7, fig:shrp-clause. The graph of a clause, and its only cover with the outer arc e2 and no other one.

The program lists the covers for each set of outer arcs: one for each proper subset, none for all three.
"""

from itertools import permutations, product
from math import hypot

from mhb.figlib import FULL, figure

INNER = [(1, 2), (2, 1), (1, 4), (4, 1), (2, 4), (4, 2), (3, 4), (4, 3)]
OUTER = {1: (1, 2), 2: (2, 3), 3: (3, 1)}


def covers(chosen):
    """The covers that contain the outer arcs in chosen and no other outer arc, as the sets of their inner arcs."""
    used = [OUTER[k] for k in chosen]
    rows = [v for v in (1, 2, 3, 4) if v not in [a for a, _ in used]]
    cols = [v for v in (1, 2, 3, 4) if v not in [b for _, b in used]]
    return [set(zip(rows, s)) for s in permutations(cols) if all(a in INNER for a in zip(rows, s))]


for bits in product((0, 1), repeat=3):
    assert len(covers([k for k in (1, 2, 3) if bits[k - 1]])) == (0 if all(bits) else 1)
ONE = covers([2])[0]
assert ONE == {(1, 2), (3, 4), (4, 1)}

R = 0.17
PLACE = {1: (-1.25, -0.72), 2: (1.25, -0.72), 3: (0.0, 1.45), 4: (0.0, 0.0)}
BEND = {(1, 2): 0.13, (2, 1): 0.13}

ALT = ("Two drawings of a graph with the vertices 1 at the lower left, 2 at the lower right, 3 at the top and the centre 4. In the left "
       "drawing black arrows go in both directions between 1 and 2, and between 4 and each of 1, 2 and 3. Three thick coloured arrows run "
       "around the outside: e1 from 1 to 2 below, e2 from 2 to 3 at the right, and e3 from 3 to 1 at the left. In the right drawing the cycle from 1 to 2, by "
       "e2 to 3, to 4 and back to 1 has thick arrows, the arrow e2 in colour and the others in black. All other arrows are light grey.")


def bent(p, q, by):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = hypot(dx, dy)
    nx, ny = -dy / d, dx / d
    pts = [(p[0] + t * dx + 4 * by * t * (1 - t) * nx, p[1] + t * dy + 4 * by * t * (1 - t) * ny)
           for t in (i / 80 for i in range(81))]
    return [z for z in pts if min(hypot(z[0] - p[0], z[1] - p[1]), hypot(z[0] - q[0], z[1] - q[1])) > R + 0.05]


@figure("d14-shrp-clause", size=(FULL, 2.1), alt=ALT)
def clause(c):
    for x0, cover in ((0, None), (4.9, ONE)):
        at = {v: (x + x0, y) for v, (x, y) in PLACE.items()}
        for a in sorted(INNER, key=lambda a: cover is not None and a in cover):
            on = cover is not None and a in cover
            c.path(bent(at[a[0]], at[a[1]], BEND.get(a, 0.08)), arrow="->",
                   color="ink" if cover is None or on else "light", width=1.8 if on else 0.9)
        for k, (i, j) in OUTER.items():
            on = cover is None or k == 2
            c.path(bent(at[i], at[j], -0.62 if k == 1 else -0.5), arrow="->", color="accent" if on else "light",
                   width=1.8 if on else 0.9)
        where = {1: (0.0, -1.6), 2: (1.42, 0.62), 3: (-1.42, 0.62)}
        for k, (x, y) in where.items():
            if cover is None or k == 2:
                c.label((x + x0, y), f"e_{k}", pos="center", size="footnotesize")
        for v in at:
            c.circle(at[v], R, width=1.0, fill="white")
            c.label(at[v], str(v), pos="center", size="footnotesize")
    c.view(-2.0, 6.9, -1.8, 1.7)
