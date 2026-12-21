"""G5, Chapter 7, fig:exc-zigzag. The zigzag that defines the connecting homomorphism.

A short exact sequence 0 -> A -> B -> C -> 0 of chain complexes is drawn as three columns, one for each complex, with
the degree n in the top row and n - 1 in the bottom row. The maps i and j go to the right, and the boundary maps go
down. Each group is a rounded box with an element as a dot: c in C_n, b in B_n, d b in B_(n-1) and a in A_(n-1). The
zigzag in the accent goes from c back along j to b, down along d to d b, and back along i to a. The program checks
that each step of the zigzag is a map of the diagram: a step to the left along a row is i or j taken backwards, and a
step down a column is d.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

COLS = {"A": 0.0, "B": 2.4, "C": 4.8}
ROWS = {"n": 1.3, "n-1": 0.0}
W, H = 1.3, 0.75


def box(col, row):
    return np.array([COLS[col], ROWS[row]])


ELEMENTS = {"c": ("C", "n"), "b": ("B", "n"), "db": ("B", "n-1"), "a": ("A", "n-1")}
ZIGZAG = ["c", "b", "db", "a"]
MAPS = {("B", "C"): "j", ("A", "B"): "i"}

for s, t in zip(ZIGZAG, ZIGZAG[1:]):
    (c0, r0), (c1, r1) = ELEMENTS[s], ELEMENTS[t]
    if r0 == r1:
        assert (c1, c0) in MAPS, (s, t)
    else:
        assert c0 == c1 and r0 == "n" and r1 == "n-1", (s, t)
assert ELEMENTS[ZIGZAG[0]][0] == "C" and ELEMENTS[ZIGZAG[-1]][0] == "A"

ALT = ("A diagram of six boxes in two rows and three columns. The columns are A, B and C, the top row has degree n "
       "and the bottom row degree n minus 1. Arrows i and j go to the right along each row, and boundary arrows go "
       "down each column. Zeros stand at both ends of each row. A coloured path starts at c in C_n, goes left to b in "
       "B_n, down to the boundary of b in B_(n-1), and left to a in A_(n-1).")

SPOT = {"c": (0.15, 0.0), "b": (0.15, 0.0), "db": (0.15, 0.0), "a": (0.15, 0.0)}
NAMES = {"c": "c", "b": "b", "db": "\\partial b", "a": "a"}


def spot(e):
    col, row = ELEMENTS[e]
    return box(col, row) + np.array(SPOT[e])


@figure("g5-exc-zigzag", size=(WIDE, 2.0), alt=ALT)
def plot(c):
    for col in COLS:
        for row in ROWS:
            x, y = box(col, row)
            c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.12, color="ink", width=0.7,
                           fill=tint("accent", 0.92))
            sub = "n" if row == "n" else "n-1"
            if row == "n":
                c.label((x - W / 2 + 0.05, y + H / 2), f"{col}_{{{sub}}}", pos="above right", size="footnotesize")
            else:
                c.label((x - W / 2 + 0.05, y - H / 2), f"{col}_{{{sub}}}", pos="below right", size="footnotesize")
    for row, y in ROWS.items():
        c.arrow((-1.35, y), (-W / 2 - 0.08, y), width=0.6)
        c.label((-1.45, y), "0", pos="left")
        c.arrow((COLS["A"] + W / 2 + 0.08, y), (COLS["B"] - W / 2 - 0.08, y), width=0.6, label="i", pos="above",
                at=0.5)
        c.arrow((COLS["B"] + W / 2 + 0.08, y), (COLS["C"] - W / 2 - 0.08, y), width=0.6, label="j", pos="above",
                at=0.5)
        c.arrow((COLS["C"] + W / 2 + 0.08, y), (COLS["C"] + W / 2 + 0.75, y), width=0.6)
        c.label((COLS["C"] + W / 2 + 0.85, y), "0", pos="right")
    for col, x in COLS.items():
        c.arrow((x - 0.4, ROWS["n"] - H / 2 - 0.05), (x - 0.4, ROWS["n-1"] + H / 2 + 0.05), width=0.6,
                label="\\partial", pos="left", at=0.5)
    for e in ZIGZAG:
        c.point(spot(e), NAMES[e], pos="left" if e == "b" else "below", color="accent")
    for s, t in zip(ZIGZAG, ZIGZAG[1:]):
        p, q = spot(s), spot(t)
        d = (q - p) / np.linalg.norm(q - p)
        c.arrow(p + 0.12 * d, q - 0.12 * d, color="accent", width=1.3, dash="dashed" if s != "b" else "solid")
