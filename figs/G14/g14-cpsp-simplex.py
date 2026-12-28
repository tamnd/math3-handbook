"""G14, Chapter 3, fig:cpsp-simplex. The nonempty sets of {0, 1, 2} that contain N, as faces of a triangle.

The program counts the faces of each dimension and computes the cohomology of the complex by ranks over the rationals.
"""

from itertools import combinations

import numpy as np

from mhb.figlib import FULL, figure

FACES = [[s for s in combinations(range(3), p + 1)] for p in range(3)]
CASES = ((), (0,), (0, 1), (0, 1, 2))
RANKS = {(): (3, 3, 1), (0,): (1, 2, 1), (0, 1): (0, 1, 1), (0, 1, 2): (0, 0, 1)}
CLASSES = {(): [1, 0, 0], (0,): [0, 0, 0], (0, 1): [0, 0, 0], (0, 1, 2): [0, 0, 1]}


def inside(n, s):
    return set(n) <= set(s)


for n in CASES:
    parts = [[s for s in level if inside(n, s)] for level in FACES]
    assert tuple(map(len, parts)) == RANKS[n]
    ranks = [0]
    for p in range(2):
        d = np.zeros((len(parts[p + 1]), len(parts[p])))
        for i, t in enumerate(parts[p + 1]):
            for k in range(len(t)):
                s = t[:k] + t[k + 1:]
                if s in parts[p]:
                    d[i, parts[p].index(s)] = (-1) ** k
        ranks.append(int(np.linalg.matrix_rank(d)) if d.size else 0)
    ranks.append(0)
    assert [len(parts[p]) - ranks[p] - ranks[p + 1] for p in range(3)] == CLASSES[n]

ALT = ("Four triangles with the corners 0, 1, 2. For N empty all corners, edges and the inside are colored, with the "
       "ranks 3, 3, 1. For N = {0} the corner 0, the edges 01 and 02 and the inside are colored, with the ranks 1, 2, "
       "1. For N = {0, 1} the edge 01 and the inside, with the ranks 0, 1, 1. For N = {0, 1, 2} only the inside, "
       "with the ranks 0, 0, 1.")


@figure("g14-cpsp-simplex", size=(FULL, 1.75), alt=ALT)
def simplex(c):
    names = (r"N = \varnothing", r"N = \{0\}", r"N = \{0, 1\}", r"N = \{0, 1, 2\}")
    for k, n in enumerate(CASES):
        x = 3.3 * k
        corner = [(x, 0), (x + 2, 0), (x + 1, 1.73)]
        c.region(corner, color="accent", k=0.8)
        for i, j in FACES[1]:
            good = inside(n, (i, j))
            c.segment(corner[i], corner[j], color="accent" if good else "muted", width=2.0 if good else 0.6,
                      dash="solid" if good else "dashed")
        for i in range(3):
            good = inside(n, (i,))
            c.point(corner[i], str(i), pos=("below left", "below right", "above")[i], size="footnotesize",
                    color="accent" if good else "muted", hollow=not good, r=2.6 if good else 2.0)
        c.label((x + 1, 2.45), names[k], pos="above", size="small")
        a, b, d = RANKS[n]
        c.label((x + 1, -0.55), rf"{a} \to {b} \to {d}", pos="below", size="small")
