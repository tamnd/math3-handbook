"""G17, Chapter 11, fig:spcc-flag.

A vertex with three squares, a corner of a solid cube, and a vertex with four squares in the plane, each above its link.
The program builds the link from the list of the squares and cubes, and it tests whether the link is flag.
"""

import itertools
import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

E = {1: (-0.78, -0.5), 2: (1.0, -0.24), 3: (0.0, 1.0)}          # the three edges at the corner of the cube
F = {1: (1.0, 0.0), 2: (0.0, 1.0), 3: (-1.0, 0.0), 4: (0.0, -1.0)}
THREE = [(1, 2), (2, 3), (1, 3)]
FOUR = [(1, 2), (2, 3), (3, 4), (1, 4)]
LOW = -2.05                                                     # the height of the centre of the link


def flag(squares, cubes):
    """Tells if each triple that is pairwise joined is filled."""
    joined = {frozenset(s) for s in squares}
    names = sorted({x for s in squares for x in s})
    triples = [t for t in itertools.combinations(names, 3) if all(frozenset(p) in joined for p in
                                                                  itertools.combinations(t, 2))]
    return all(t in cubes for t in triples), len(names), len(joined), len(triples)


assert flag(THREE, []) == (False, 3, 3, 1)
assert flag(THREE, [(1, 2, 3)]) == (True, 3, 3, 1)
assert flag(FOUR, []) == (True, 4, 4, 0)
ALT = ("Three pictures, each with a link below it. First: three squares at a corner of a cube, open to the front. Around "
       "the corner is a small triangle, and the link is a triangle without interior. Second: the solid cube, and the link "
       "is a filled triangle. Third: four squares around a vertex in the plane, and the link is a loop with four edges.")


def add(*pts):
    return (sum(p[0] for p in pts), sum(p[1] for p in pts))


def times(k, p):
    return (k * p[0], k * p[1])


def link(panel, n, filled=False):
    turn = [math.radians(90 + 360 * i / n) for i in range(n)]
    pts = [(0.52 * math.cos(t), LOW + 0.52 * math.sin(t)) for t in turn]
    panel.path(pts, color="accent", width=1.6, closed=True, fill=tint("accent", 0.7) if filled else None)
    for p in pts:
        panel.point(p, r=2)


@figure("g17-spcc-flag", size=(FULL, 2.6), panels=3, share=True, alt=ALT)
def flags(a, b, c):
    for panel in (a, b, c):
        panel.view(-1.45, 1.45, -2.65, 1.45)
    for panel, solid in ((a, False), (b, True)):
        for i, j in THREE:
            shade = {(1, 2): 0.72, (2, 3): 0.9, (1, 3): 0.82}[i, j]
            panel.path([(0, 0), E[i], add(E[i], E[j]), E[j]], color=None, closed=True, fill=tint("muted", shade))
        for i, j in THREE:
            panel.path([E[i], add(E[i], E[j]), E[j]], width=1.0)
        for i in E:
            panel.path([(0, 0), E[i]], width=1.0, dash="dashed" if solid else "solid")
        ring = [times(0.36, E[i]) for i in E]
        panel.path(ring, color="accent", width=1.6, closed=True, fill=tint("accent", 0.7) if solid else None)
        if solid:
            top = add(E[1], E[2], E[3])
            for i, j in THREE:
                panel.path([add(E[i], E[j]), top], width=1.0)
        panel.point((0, 0), r=2)
        link(panel, 3, solid)
    for i, j in FOUR:
        c.path([(0, 0), F[i], add(F[i], F[j]), F[j]], color="ink", width=1.0, closed=True, fill=tint("muted", 0.86))
    c.path([times(0.36, F[i]) for i in F], color="accent", width=1.6, closed=True)
    c.point((0, 0), r=2)
    link(c, 4)
    a.caption = "(a)~three squares"
    b.caption = "(b)~a solid cube"
    c.caption = "(c)~four squares"
