"""F1, Chapter 1, fig:stmt-truth-rows. The tree of truth values for three letters p, q, r: 2^3 = 8 rows.

Each level chooses T (left) or F (right) for one letter. The leaves, read from left to right, are the rows of the
truth table in the order of the book. The path T, F, T is in the accent. The program builds the rows from the tree and
checks them against the order of the Go function Rows: bit 0 stands for T.
"""

from itertools import product

from mhb.figlib import FULL, figure

LETTERS = ["p", "q", "r"]
PICK = ("T", "F", "T")
ROWS = ["".join(r) for r in product("TF", repeat=3)]
assert ROWS == ["".join("TF"[(k >> (2 - i)) & 1] for i in range(3)) for k in range(8)]
assert len(ROWS) == 2 ** 3

ALT = ("A binary tree with three levels labelled p, q and r. At each node one branch is marked T and the other F. "
       "The eight leaves are labelled TTT, TTF, TFT, TFF, FTT, FTF, FFT and FFF. The path T, F, T is highlighted.")


@figure("f1-truth-rows", size=(FULL, 2.3), alt=ALT)
def tree(c):
    dy = 0.85
    xs = {(): 0.0}
    for depth in range(1, 4):
        half = 4.0 / 2 ** depth
        for path in product("TF", repeat=depth):
            parent = xs[path[:-1]]
            x = parent - half if path[-1] == "T" else parent + half
            xs[path] = x
            on = path == PICK[:depth]
            p0, p1 = (parent, -(depth - 1) * dy), (x, -depth * dy)
            c.segment(p0, p1, color="accent" if on else "muted", width=1.2 if on else 0.6)
            mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
            side = "left" if path[-1] == "T" else "right"
            c.label(mid, r"\mathsf{" + path[-1] + "}", pos=("above " + side) if depth == 1 else side,
                    color="accent" if on else "ink", size="footnotesize")
    for path, x in xs.items():
        on = path == PICK[:len(path)]
        c.point((x, -len(path) * dy), color="accent" if on else "ink", r=1.6)
    for depth, name in enumerate(LETTERS, start=1):
        c.label((-4.6, -(depth - 0.5) * dy), name, pos="center")
    for row in ROWS:
        x = xs[tuple(row)]
        c.label((x, -3 * dy), r"\mathsf{" + row + "}", pos="below", size="footnotesize",
                color="accent" if tuple(row) == PICK else "ink")
