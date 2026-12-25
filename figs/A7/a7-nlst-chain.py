"""A7, Chapter 6, fig:nlst-chain. The chain (0), (z), (y, z), (x, y, z) in k[x, y, z] and its varieties.

Each variety is drawn in a cube around the origin: the space, the plane z = 0, the line y = z = 0 and the origin. The
program checks on a grid that the varieties shrink strictly, and that they are the zero sets of the generators.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

GENS = [[], [2], [1, 2], [0, 1, 2]]   # the variables that generate each prime
GRID = list(product((-1, 0, 1), repeat=3))
SETS = [{p for p in GRID if all(p[i] == 0 for i in g)} for g in GENS]
assert [len(s) for s in SETS] == [27, 9, 3, 1] and all(b < a for a, b in zip(SETS, SETS[1:]))

ALT = ("Four cubes in a row, joined by inclusion signs. In the first the whole cube is shaded, in the second the "
       "horizontal plane through its centre, in the third a line through the centre is drawn heavy, and in the fourth "
       "the centre is marked by a point. Below them stand the primes (0), (z), (y, z) and (x, y, z).")

COL = "accent"
NAMES = ["(0)", "(z)", "(y, z)", "(x, y, z)"]
WORDS = ["space", "plane", "line", "point"]
S = 3.4


def view(i, x, y, z):
    return (i * S + 0.85 * x + 0.42 * y, 0.85 * z + 0.3 * y)


@figure("a7-nlst-chain", size=(FULL, 1.75), alt=ALT)
def chain(c):
    for i in range(4):
        if i == 0:   # the outline of the cube, shaded
            hull = [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (1, 1, 1), (-1, 1, 1), (-1, -1, 1)]
            c.polygon([view(i, *p) for p in hull], fill=tint(COL, 0.85), color=None)
        if i == 1:
            c.polygon([view(i, *p) for p in ((-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0))], fill=tint(COL, 0.85),
                      color=COL, width=0.7)
        for p in product((-1, 1), repeat=3):
            for a in range(3):
                if p[a] < 0:
                    q = list(p)
                    q[a] = 1
                    hidden = all(p[b] == (1 if b == 1 else -1) for b in range(3) if b != a)
                    c.segment(view(i, *p), view(i, *q), color="muted", width=0.4, dash="dashed" if hidden else "solid")
        if i == 2:
            c.segment(view(i, -1, 0, 0), view(i, 1, 0, 0), color=COL, width=1.4)
        if i == 3:
            c.point(view(i, 0, 0, 0), color=COL, r=2.4)
        c.text((i * S, 1.34 if WORDS[i] == "line" else 1.25), WORDS[i], pos="above", size="footnotesize")
        c.label((i * S, -1.65), NAMES[i], pos="center", size="footnotesize")
        if i < 3:
            c.label(((i + 0.5) * S, 0), r"\supset", pos="center", size="footnotesize")
            c.label(((i + 0.5) * S, -1.65), r"\subset", pos="center", size="footnotesize")
