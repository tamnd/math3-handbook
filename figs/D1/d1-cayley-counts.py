"""D1, Chapter 11, fig:cayley-counts. The 16 labelled trees on the vertices 1, 2, 3, 4.

Each small square has the vertices 1, 2, 3, 4 at its corners, 1 top left and then clockwise. The first four trees are
the stars, one for each centre; the other twelve are the paths. The method: the program tries all 20 sets of three
edges of K_4, keeps those that join all four vertices, and checks that there are 16 = 4^2, with 4 stars and 12 paths.
"""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

CORNER = {1: (0.0, 0.5), 2: (0.5, 0.5), 3: (0.5, 0.0), 4: (0.0, 0.0)}
LP = {1: "above left", 2: "above right", 3: "below right", 4: "below left"}
K4 = list(itertools.combinations(range(1, 5), 2))


def connected(edges):
    seen, todo = {1}, [1]
    while todo:
        u = todo.pop()
        for a, b in edges:
            for x, y in ((a, b), (b, a)):
                if x == u and y not in seen:
                    seen.add(y)
                    todo.append(y)
    return len(seen) == 4


TREES = [s for s in itertools.combinations(K4, 3) if connected(s)]
STARS = [t for t in TREES if any(all(v in e for e in t) for v in range(1, 5))]
PATHS = [t for t in TREES if t not in STARS]
assert len(TREES) == 16 and len(STARS) == 4 and len(PATHS) == 12
ORDER = STARS + PATHS

ALT = ("Sixteen small squares in two rows of eight, each with the numbers 1 to 4 at its corners and three edges that "
       "join all four corners. The first four are stars, with all edges at one corner; the other twelve are paths "
       "through the four corners in different orders.")


@figure("d1-cayley-counts", size=(WIDE, 1.5), alt=ALT)
def cayley_counts(c):
    for k, t in enumerate(ORDER):
        dx, dy = 1.0 * (k % 8), -1.05 * (k // 8)
        at = {v: (p[0] + dx, p[1] + dy) for v, p in CORNER.items()}
        graph_plot(c, at, t, labels={v: str(v) for v in at}, lpos=LP, size="scriptsize", r=1.6)
