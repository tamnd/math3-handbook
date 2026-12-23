"""G17, Chapter 9, fig:catz-torus.

(a) A part of the tree of the free group on a and b with the axes of a and b. (b) The planes over the two axes in the
product of the tree and a line. (c) The plane over the axis of a with the lattice of <a> x Z.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

STEP = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}


def tree(depth, scale=0.5):
    # the edges (start, end, letter, on an axis) of the tree, with shorter edges farther out
    out, front = [], [((0.0, 0.0), "", True)]
    for k in range(depth):
        new = []
        for p, word, axis in front:
            for s, (x, y) in STEP.items():
                if word and s == word[-1].swapcase():
                    continue
                q = (p[0] + x * scale**k, p[1] + y * scale**k)
                stay = axis and (not word or word[-1] == s)
                out.append((p, q, s, stay))
                new.append((q, word + s, stay))
        front = new
    return out


EDGES = tree(5)
assert len(EDGES) == 4 + 12 + 36 + 108 + 324
assert sum(e[3] for e in EDGES) == 4 * 5
ALT = ("(a) A tree with four edges at each vertex. The horizontal line and the vertical line through the vertex 1 are "
       "coloured. (b) Two coloured planes in space at a right angle meet in a vertical line. (c) A plane with the "
       "points of a square lattice and a shaded square between four of them.")


@figure("g17-catz-torus", size=(FULL, 2.1), panels=3, share=False, view=(-62, 20), alt=ALT)
def torus(a, b, c):
    a.view(-2.1, 2.1, -2.1, 2.1)
    for p, q, s, axis in EDGES:
        if not axis:
            a.path([p, q], color="muted", width=0.45)
    a.path([(-1.94, 0), (1.94, 0)], color="series1", width=1.6)
    a.path([(0, -1.94), (0, 1.94)], color="series2", width=1.6)
    a.point((0, 0), "1", pos="above right", r=1.8)
    a.point((1, 0), "a", pos="below right", r=1.8, lcolor="series1")
    a.point((0, 1), "b", pos="above left", r=1.8, lcolor="series2")
    h, w = 1.35, 1.6
    b.polygon3([(-w, 0, -h), (w, 0, -h), (w, 0, h), (-w, 0, h)], fill="series1", k=0.75, edge="series1")
    b.polygon3([(0, -w, -h), (0, w, -h), (0, w, h), (0, -w, h)], fill="series2", k=0.75, edge="series2")
    b.segment3((0, 0, -h), (0, 0, h), color="ink", width=1.4)
    b.segment3((-w, 0, 0), (w, 0, 0), color="series1", width=1.4)
    b.segment3((0, -w, 0), (0, w, 0), color="series2", width=1.4)
    c.view(-2.1, 2.1, -2.1, 2.1)
    c.path([(-2, -2), (2, -2), (2, 2), (-2, 2)], color=None, closed=True, fill=tint("series1", 0.88))
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color=None, closed=True, fill=tint("series1", 0.6))
    for i in range(-1, 2):
        c.path([(-2, i), (2, i)], color="muted", width=0.4)
        c.path([(i, -2), (i, 2)], color="muted", width=0.4)
    c.path([(-2, 0), (2, 0)], color="series1", width=1.4)
    for i in range(-1, 2):
        for j in range(-1, 2):
            c.point((i, j), r=1.7)
    c.path([(0, 0), (1, 0)], color="series1", width=1.8, arrow="->")
    c.path([(0, 0), (0, 1)], color="ink", width=1.4, arrow="->")
    c.label((0.55, 0), "(a, 0)", pos="below", color="series1", size="footnotesize")
    c.label((0, 0.55), "(1, 1)", pos="left", size="footnotesize")
    a.caption = "the tree"
    b.caption = "two planes"
    c.caption = "the lattice"
