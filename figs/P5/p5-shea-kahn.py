"""P5, Chapter 3, fig:shea-kahn. One vertex v of B with its three neighbours in A, in the two cases of the proof.

The program counts the subsets of a neighbourhood with three elements that are not empty, and checks for the cube that
the vertex v is free in 18 of the 35 independent sets.
"""

import itertools

from mhb.figlib import FULL, figure, tint

EDGES = [(v, v | 1 << i) for v in range(8) for i in range(3) if not v >> i & 1]
SETS = [s for s in range(256) if all(not (s >> u & 1 and s >> v & 1) for u, v in EDGES)]
assert len(SETS) == 35 and sum(not s & 0b10110 for s in SETS) == 18
assert sum(any(t) for t in itertools.product((0, 1), repeat=3)) == 7

ALT = ("Two panels. Each shows a square v below and three circles above it in an oval, joined to v by lines. Left: the "
       "three circles are empty, and the square has a question mark. Right: the second circle is filled, and the square "
       "is empty.")


@figure("p5-shea-kahn", size=(FULL, 2.1), panels=2, alt=ALT)
def kahn(a, b):
    for c, filled in ((a, None), (b, 1)):
        c.rounded_rect(-0.5, 1.6, 2.9, 2.4, 0.38, fill=tint("accent", 0.92), color="muted", width=0.6)
        for k in range(3):
            c.segment((1.2, 0.3), (1.2 * k, 2), color="ink", width=0.8)
        for k in range(3):
            c.circle((1.2 * k, 2), 0.17, fill="accent" if k == filled else "white", color="ink", width=0.9)
        c.polygon([(1.0, 0.1), (1.4, 0.1), (1.4, 0.5), (1.0, 0.5)], fill="white", color="ink", width=0.9)
        c.label((1.0, 0.3), "v", pos="left", gap=5)
        c.label((2.9, 2), "N(v)", pos="right", gap=4)
    a.label((1.2, 0.3), "?", pos="center", size="footnotesize")
    a.caption = "chance $q_v$: $v$ is free"
    b.caption = "chance $1 - q_v$: $v \\notin I$"
