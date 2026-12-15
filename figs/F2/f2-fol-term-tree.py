"""F2, Chapter 5, fig:fol-term-tree. The formation tree of the term . + x S 0 y, that is (x + S(0)) . y, with the
weight 1 - n of each symbol of arity n.

The program checks that the weights add up to 1 and that each proper initial segment of the Polish string has weight
at most 0, as Lemma lem:fol-term-weight says.
"""

from mhb.figlib import WIDE, figure

ARITY = {"·": 2, "+": 2, "S": 1, "0": 0, "x": 0, "y": 0}
POLISH = ["·", "+", "x", "S", "0", "y"]
WEIGHT = [1 - ARITY[s] for s in POLISH]
SUMS = [sum(WEIGHT[:k + 1]) for k in range(len(POLISH))]
assert SUMS[-1] == 1 and all(s <= 0 for s in SUMS[:-1])
TEX = {"·": r"\cdot", "+": "+", "S": "S", "0": "0", "x": "x", "y": "y"}

# node: symbol, position (cm), parent
NODES = [("·", (3.0, 3.7), None), ("+", (1.8, 2.65), 0), ("x", (1.0, 1.6), 1), ("S", (2.6, 1.6), 1),
         ("0", (2.6, 0.55), 3), ("y", (4.2, 2.65), 0)]
assert [n[0] for n in NODES] == POLISH   # the nodes are listed in the order of the Polish string

ALT = ("A tree with root the multiplication symbol, weight minus 1. Its children are the plus symbol, weight minus 1, "
       "and y, weight 1. The children of plus are x, weight 1, and S, weight 0, and the child of S is 0, weight 1. "
       "On the right, the Polish string times, plus, x, S, 0, y with the weights minus 1, minus 1, 1, 0, 1, 1 and "
       "the running sums minus 1, minus 2, minus 1, minus 1, 0, 1.")

H_IN = 1.85


@figure("f2-fol-term-tree", size=(WIDE, H_IN), alt=ALT)
def tree(c):
    W, H = (WIDE - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    for sym, (x, y), p in NODES:
        if p is not None:
            px, py = NODES[p][1]
            c.segment((px, py - 0.25), (x, y + 0.25), color="muted", width=0.5)
    for sym, (x, y), p in NODES:
        c.circle((x, y), 0.25, color="ink", width=0.5, fill="white")
        c.label((x, y), TEX[sym], pos="center", size="small")
        c.label((x + 0.3, y + 0.2), str(1 - ARITY[sym]), pos="right", size="scriptsize", color="accent", gap=0)
    x0, dx = 5.6, 0.6
    rows = [("string", [TEX[s] for s in POLISH]), ("weight", [str(w) for w in WEIGHT]),
            ("sum", [str(s) for s in SUMS])]
    for r, (name, cells) in enumerate(rows):
        y = 3.2 - r * 0.8
        c.text((x0 - 0.1, y), name, pos="left", size="scriptsize", color="muted", gap=0)
        for k, cell in enumerate(cells):
            col = "accent" if r > 0 else "ink"
            c.label((x0 + 0.3 + k * dx, y), cell, pos="center", size="footnotesize", color=col)
