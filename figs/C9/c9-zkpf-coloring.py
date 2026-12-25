"""C9, Chapter 9, fig:zkpf-coloring. One round of the proof for a 3-coloring of the Petersen graph.

The Petersen graph has the 2-subsets of {1, ..., 5} as vertices, two of them adjacent when they are disjoint. The
outer five-cycle is 12, 34, 15, 23, 45, and each inner vertex sits next to its outer neighbor. The coloring is the one
of the example in Section 9.4: 12, 13, 14, 15 get 1, then 23, 24, 25 get 2, and 34, 35, 45 get 3. The prover renames
the colors by tau = (1 -> 2, 2 -> 3, 3 -> 1). The verifier asks for the edge {12, 35}, and the two boxes at its ends
open to 2 and 1. The program asserts that the drawing has exactly the 15 edges of the definition, that the coloring is
proper, and that the opened colors are different.
"""

import math
from itertools import combinations

from mhb.figlib import figure, style, tint

SETS = [frozenset(s) for s in combinations(range(1, 6), 2)]
EDGES = {frozenset((a, b)) for a, b in combinations(SETS, 2) if not a & b}
assert len(SETS) == 10 and len(EDGES) == 15


def name(s):
    return "".join(str(i) for i in sorted(s))


def v(text):
    return frozenset(int(ch) for ch in text)


OUTER = [v(t) for t in ("12", "34", "15", "23", "45")]
INNER = [v(t) for t in ("35", "25", "24", "14", "13")]
POS = {}
for k, (o, i) in enumerate(zip(OUTER, INNER)):
    a = math.radians(90 + 72 * k)
    POS[o] = (1.7 * math.cos(a), 1.7 * math.sin(a))
    POS[i] = (0.85 * math.cos(a), 0.85 * math.sin(a))
    assert frozenset((o, i)) in EDGES
for k in range(5):
    assert frozenset((OUTER[k], OUTER[(k + 1) % 5])) in EDGES
    assert frozenset((INNER[k], INNER[(k + 2) % 5])) in EDGES
assert len(POS) == 10

COLOR = {s: (1 if 1 in s else 2 if 2 in s else 3) for s in SETS}
assert [name(s) for s in SETS if COLOR[s] == 1] == ["12", "13", "14", "15"]
assert [name(s) for s in SETS if COLOR[s] == 3] == ["34", "35", "45"]
assert all(COLOR[a] != COLOR[b] for a, b in map(tuple, EDGES))
TAU = {1: 2, 2: 3, 3: 1}
OPEN = (v("12"), v("35"))
assert frozenset(OPEN) in EDGES and [TAU[COLOR[s]] for s in OPEN] == [2, 1]

ALT = ("Two drawings of the Petersen graph, an outer five-cycle and an inner five-pointed star. Left: each vertex shows "
       "its color, 1, 2 or 3, and its name, a pair of digits. Right: each vertex is a closed gray box, except the two "
       "ends of the edge from 12 to 35, which is drawn thick; their boxes are open and show the renamed colors 2 and "
       "1.")


def ring(c, p, r, fill, color="ink"):
    pts = [(p[0] + r * math.cos(t), p[1] + r * math.sin(t)) for t in [2 * math.pi * j / 40 for j in range(40)]]
    c.polygon(pts, fill=fill, color=color, width=style.CTRL)


def square(c, p, r, fill, color="ink"):
    c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)], fill=fill,
              color=color, width=style.CTRL)


def outward(s):
    x, y = POS[s]
    return math.degrees(math.atan2(y, x)) - (40 if s in INNER else 0)


@figure("c9-zkpf-coloring", size=(5.3, 2.5), panels=2, aspect="equal", alt=ALT)
def coloring(a, b):
    for c in (a, b):
        c.view(-2.3, 2.3, -2.0, 2.3)
        for e in EDGES:
            p, q = (POS[s] for s in e)
            thick = c is b and e == frozenset(OPEN)
            c.segment(p, q, color="accent" if thick else "ink", width=style.CURVE if thick else style.CONSTR)
    for s in SETS:
        ring(a, POS[s], 0.19, "white")
        a.label(POS[s], str(COLOR[s]), pos="center", size="footnotesize")
        a.label(POS[s], name(s), pos=outward(s), size="scriptsize", gap=7, math=False)
        if s in OPEN:
            square(b, POS[s], 0.19, "white", color="accent")
            b.label(POS[s], str(TAU[COLOR[s]]), pos="center", size="footnotesize")
        else:
            square(b, POS[s], 0.17, tint("muted", 0.55), color="muted")
        b.label(POS[s], name(s), pos=outward(s), size="scriptsize", gap=7, math=False)
