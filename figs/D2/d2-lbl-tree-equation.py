"""D2, Chapter 8, fig:lbl-tree-equation. A rooted tree on [9] as the root and a set of subtrees.

The method: the tree has the root 6 with the children 4, 9, 3; 4 has the children 1 and 8, 9 has the child 2, 3 has
the child 5 and 5 has the child 7. The program removes the root, collects the vertices below each child, and checks
that the subtrees lie on {1, 4, 8}, {2, 9} and {3, 5, 7}, which split the other 8 labels. Each subtree gets a series
colour and a light box of the same colour; the root and its edges are ink.
"""

from mhb.figlib import FULL, figure, style, tint

PARENT = {4: 6, 9: 6, 3: 6, 1: 4, 8: 4, 2: 9, 5: 3, 7: 5}
ROOT = 6


def below(v):
    out = {v}
    for w, p in PARENT.items():
        if p == v:
            out |= below(w)
    return out


KIDS = [4, 9, 3]
SUBS = [below(k) for k in KIDS]
assert SUBS == [{1, 4, 8}, {2, 9}, {3, 5, 7}]
assert sorted(v for s in SUBS for v in s) == [v for v in range(1, 10) if v != ROOT]

POS = {6: (2.2, 1.0), 4: (0.4, 0.0), 1: (-0.15, -0.9), 8: (0.95, -0.9), 9: (2.2, 0.0), 2: (2.2, -0.9),
       3: (4.0, 0.0), 5: (4.0, -0.9), 7: (4.0, -1.8)}

ALT = ("A rooted tree with the root 6 at the top and three children 4, 9 and 3. Under 4 are 1 and 8, under 9 is 2, "
       "and under 3 is 5 with 7 under it. Each of the three subtrees, on {1, 4, 8}, {2, 9} and {3, 5, 7}, has its own "
       "colour and sits in a light box of that colour. Beside the tree is the equation T = Z star SET(T).")

R = 0.22


@figure("d2-lbl-tree-equation", size=(FULL * 0.85, 1.75), alt=ALT)
def tree(c):
    boxes = [(-0.5, -1.15, 1.3, 0.3), (1.85, -1.15, 2.55, 0.3), (3.65, -2.05, 4.35, 0.3)]
    for k, (x0, y0, x1, y1) in enumerate(boxes):
        col = f"series{k + 1}"
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=None, fill=tint(col, 0.88), layer=0)
    for v, p in PARENT.items():
        col = "ink" if p == ROOT else next(f"series{k + 1}" for k, s in enumerate(SUBS) if v in s)
        c.segment(POS[p], POS[v], color=col, width=style.CURVE)
    for v, p in POS.items():
        col = "ink" if v == ROOT else next(f"series{k + 1}" for k, s in enumerate(SUBS) if v in s)
        c.circle(p, R, color=col, width=style.VECTOR, fill="white" if v == ROOT else f"{col}!15")
        c.label(p, str(v), pos="center", size="footnotesize")
    c.label((7.0, 0.0), r"\mathcal{T} = \mathcal{Z} \star \operatorname{SET}(\mathcal{T})", pos="center",
            size="small")
