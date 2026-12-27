"""D14, Chapter 10, fig:ipsp-graphs. The path and the star with four vertices, and a permuted copy of the path.

The program finds the copies of both graphs and checks from which graph the third one comes.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

PATH = [(1, 2), (2, 3), (3, 4)]
STAR = [(1, 2), (1, 3), (1, 4)]
COPY = [(3, 1), (1, 4), (4, 2)]


def edges(g):
    return frozenset(frozenset(e) for e in g)


def copies(g):
    return {edges([(p[a - 1], p[b - 1]) for a, b in g]) for p in permutations((1, 2, 3, 4))}


assert len(copies(PATH)) == 12 and len(copies(STAR)) == 4 and not copies(PATH) & copies(STAR)
assert edges(COPY) in copies(PATH)

ALT = ("Three graphs, each with the vertices 1 at the bottom left, 2 at the top left, 3 at the top right and 4 at the bottom right of a square. "
       "The first has the title path and the edges 1-2, 2-3 and 3-4. The second has the title star and the edges 1-2, 1-3 and 1-4. "
       "The third has the title copy and the edges 3-1, 1-4 and 4-2. Its edges 3-1 and 4-2 are the diagonals of the square.")

AT = {1: (0, 0), 2: (0, 1.5), 3: (1.9, 1.5), 4: (1.9, 0)}
R = 0.24


@figure("d14-ipsp-graphs", size=(FULL, 1.45), alt=ALT)
def draw(c):
    for x0, title, g in ((0.0, "path", PATH), (4.3, "star", STAR), (8.6, "copy", COPY)):
        for a, b in g:
            (xa, ya), (xb, yb) = AT[a], AT[b]
            c.segment((xa + x0, ya), (xb + x0, yb), width=1.1, color="accent" if g is COPY else "ink")
        for v, (x, y) in AT.items():
            c.circle((x + x0, y), R, width=0.8, fill="white")
            c.label((x + x0, y), str(v), pos="center", size="footnotesize")
        c.text((x0 + 0.95, 2.15), title, size="small")
    c.view(-0.6, 11.1, -0.35, 2.4)
