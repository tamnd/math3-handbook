"""D2, Chapter 10, fig:pol-opening. The 10 colourings of the faces of a cube with two colours, up to rotation.

The method: the program builds the 24 rotations of the cube from a quarter turn about the vertical axis and a quarter
turn about a horizontal axis, acting on the six unit normals of the faces. It sorts the 64 sets of black faces into
classes under the rotations, checks that there are 10 classes with sizes 1, 1, 2, 2, 2, 1, 1 by the number of black
faces, and checks that the ten drawn sets lie in ten different classes. Each set is drawn on the cross net of the cube.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

FACES = {"U": (0, 0, 1), "D": (0, 0, -1), "F": (0, -1, 0), "B": (0, 1, 0), "L": (-1, 0, 0), "R": (1, 0, 0)}
NAME = {v: k for k, v in FACES.items()}


def rz(p):
    return (-p[1], p[0], p[2])


def rx(p):
    return (p[0], -p[2], p[1])


def group():
    gens = [rz, rx]
    elems = {tuple(FACES[f] for f in "UDFBLR")}
    frontier = list(elems)
    while frontier:
        new = []
        for e in frontier:
            for g in gens:
                h = tuple(g(p) for p in e)
                if h not in elems:
                    elems.add(h)
                    new.append(h)
        frontier = new
    return [dict(zip([FACES[f] for f in "UDFBLR"], e)) for e in elems]


G = group()
assert len(G) == 24


def orbit(s):
    return frozenset(frozenset(NAME[g[FACES[f]]] for f in s) for g in G)


ALLSETS = [frozenset(c) for k in range(7) for c in combinations("UDFBLR", k)]
CLASSES = {orbit(s) for s in ALLSETS}
assert len(CLASSES) == 10
BYK = [sum(1 for o in CLASSES if len(next(iter(o))) == k) for k in range(7)]
assert BYK == [1, 1, 2, 2, 2, 1, 1]

DRAWN = ["", "U", "UD", "UF", "UFR", "UFD", "FBLR", "DBLR", "DBLRF", "UDFBLR"]
assert len({orbit(frozenset(s)) for s in DRAWN}) == 10
KIND = {2: "series1", 3: "series2", 4: "series3"}
WORDS = {"UD": "opposite", "UF": "adjacent", "UFR": "corner", "UFD": "band", "FBLR": "white opposite",
         "DBLR": "white adjacent"}

NET = {"L": (0, 1), "F": (1, 1), "R": (2, 1), "B": (3, 1), "U": (1, 2), "D": (1, 0)}

ALT = ("Ten unfolded cubes in two rows of five, each a cross of six squares with some squares black. Under each "
       "net is the number of black faces: 0, 1, 2, 2, 3 in the first row and 3, 4, 4, 5, 6 in the second. The two "
       "nets with 2 black faces, opposite and adjacent, have frames in one colour, the two with 3 black faces, at a "
       "corner and in a band, in a second colour, and the two with 4 black faces in a third colour.")


@figure("d2-pol-opening", size=(FULL, 2.4), alt=ALT)
def opening(c):
    for k, s in enumerate(DRAWN):
        x0 = 5.6 * (k % 5)
        y0 = -5.6 * (k // 5)
        n = len(s)
        for f, (i, j) in NET.items():
            sq = [(x0 + i, y0 + j), (x0 + i + 1, y0 + j), (x0 + i + 1, y0 + j + 1), (x0 + i, y0 + j + 1)]
            c.polygon(sq, fill="ink" if f in s else "white", color="ink", width=style.VECTOR)
        if n in KIND:
            c.rounded_rect(x0 - 0.35, y0 - 1.55, x0 + 4.35, y0 + 3.35, 0.3, color=KIND[n], width=style.VECTOR)
        c.text((x0 + 2, y0 - 0.55), f"{n} black", size="scriptsize", color=KIND.get(n, "ink"))
        if s in WORDS:
            c.text((x0 + 2, y0 - 1.05), WORDS[s], size="scriptsize", color=KIND[n])
