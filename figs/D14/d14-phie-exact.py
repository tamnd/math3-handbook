"""D14, Chapter 4, fig:phie-exact. The 5-cycle twice: an independent set of 2 vertices, and a set of 3 vertices.

The program checks that {1, 3} is independent, that each of the 10 sets of 3 vertices contains an edge, and that 3-4
is the only edge inside {1, 3, 4}.
"""

import itertools
import math

from mhb.figlib import WIDE, figure

EDGES = [(i, (i + 1) % 5) for i in range(5)]
AT = [(1.35 * math.sin(2 * math.pi * i / 5), 1.35 * math.cos(2 * math.pi * i / 5)) for i in range(5)]


def inside(s):
    return [e for e in EDGES if set(e) <= set(s)]


TRIPLES = list(itertools.combinations(range(5), 3))
assert inside({1, 3}) == [] and len(TRIPLES) == 10 and all(inside(s) for s in TRIPLES)
assert inside({1, 3, 4}) == [(3, 4)]

ALT = ("Two copies of a cycle with five vertices, numbered 0 to 4 clockwise from the top. In the left copy the "
       "vertices 1 and 3 are filled, and no edge joins them. In the right copy the vertices 1, 3 and 4 are filled, "
       "and the edge from 3 to 4 is thick. Below the left copy: Statement 1, some set of 2 vertices is independent. "
       "Below the right copy: Statement 2, no set of 3 vertices is independent.")


@figure("d14-phie-exact", size=(WIDE, 2.3), alt=ALT)
def exact(c):
    texts = [("Statement 1: some set of 2", "vertices is independent"),
             ("Statement 2: no set of 3", "vertices is independent")]
    for x0, chosen, (one, two) in zip((0.0, 5.2), ({1, 3}, {1, 3, 4}), texts):
        at = [(x0 + x, y) for x, y in AT]
        for a, b in EDGES:
            bad = {a, b} <= chosen
            c.segment(at[a], at[b], color="accent" if bad else "ink", width=2.6 if bad else 0.8)
        for i, p in enumerate(at):
            c.circle(p, 0.15, color="accent" if i in chosen else "ink", width=0.9,
                     fill="accent" if i in chosen else "white")
            c.label((x0 + 1.31 * AT[i][0], 1.31 * AT[i][1]), str(i), pos="center")
        c.text((x0, -1.95), one, size="footnotesize")
        c.text((x0, -2.4), two, size="footnotesize")
    c.view(-2.2, 7.4, -2.7, 2.0)
