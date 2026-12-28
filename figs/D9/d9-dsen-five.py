"""D9, Chapter 3, fig:dsen-five. Five vertices of the cube Q_3 that form a path, drawn with the face x_3 = 1 outside and
the face x_3 = -1 inside. Checked over all 56 sets of five vertices: each has a vertex with at least 2 neighbours in
the set, and in the path the largest number of neighbours is 2."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from itertools import combinations, product  # noqa: E402

VERTS = list(product((1, -1), repeat=3))
EDGES = [(u, v) for u, v in combinations(VERTS, 2) if sum(a != b for a, b in zip(u, v)) == 1]
PATH = [(-1, 1, 1), (-1, -1, 1), (1, -1, 1), (1, -1, -1), (1, 1, -1)]


def most(S):
    """The largest number of neighbours in S of a vertex of S."""
    return max(sum((u, v) in EDGES or (v, u) in EDGES for v in S) for u in S)


assert all(sum(a != b for a, b in zip(u, v)) == 1 for u, v in zip(PATH, PATH[1:]))
assert most(PATH) == 2
assert min(most(S) for S in combinations(VERTS, 5)) == 2
assert min(most(S) for S in combinations(VERTS, 4)) == 0

ALT = ("A cube drawn as a large square with a small square inside it and four lines that join their corners. Five "
       "corners are filled dots and three are hollow. Thick lines join the filled dots in a path of four edges. "
       "Each corner has a label of three signs.")


def at(x):
    """The face x_3 = 1 is the outer square, the face x_3 = -1 the inner one; x_1 runs to the right, x_2 up."""
    s = 1.0 if x[2] == 1 else 0.45
    return (-s * x[0], s * x[1])


def name(x):
    return "".join("+" if a == 1 else "-" for a in x)


@figure("d9-dsen-five", size=(2.6, 2.4), aspect="equal", alt=ALT)
def draw(c):
    for u, v in EDGES:
        inside = u in PATH and v in PATH
        c.segment(at(u), at(v), color="accent" if inside else "muted",
                  width=style.CURVE * 1.8 if inside else style.CTRL)
    for x in VERTS:
        px, py = at(x)
        if x[2] == -1:    # the inner square: the label goes inside it, off the diagonal edges
            pos = ("below" if py > 0 else "above") + (" left" if px > 0 else " right")
        else:
            pos = ("above" if py > 0 else "below") + (" right" if px > 0 else " left")
        c.point(at(x), name(x), pos=pos, hollow=x not in PATH, r=2.4, size="footnotesize")
