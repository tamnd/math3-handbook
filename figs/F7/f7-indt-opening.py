"""F7, Chapter 8, fig:indt-opening. The declaration of binary trees and the type of its recursor.

DECL is the declaration of Tree in examples/F7/indt, and REC is the recursor type that `indt -decl Tree` prints for
it. The program splits REC at its arrows, finds the case of each constructor (the part whose result is the motive at
that constructor), and joins each constructor line to its case: leaf on the left, node on the right.
"""

from f7indt import split_arrows, tex, width

from mhb.figlib import FULL, figure

DECL = ["inductive Tree (α : Type)", "| leaf : Tree α", "| node : Tree α → α → Tree α → Tree α"]
REC = ("{α : Type} → {motive : Tree α → Sort u} → motive Tree.leaf → ((l : Tree α) → (a : α) → (r : Tree α) → "
       "motive l → motive r → motive (Tree.node l a r)) → (t : Tree α) → motive t")

PARTS = split_arrows(REC)
assert len(PARTS) == 6 and PARTS[0] == "{α : Type}" and PARTS[1].startswith("{motive")
LEAF, NODE = PARTS[2], PARTS[3][1:-1]
assert LEAF == "motive Tree.leaf"
NODE_PARTS = split_arrows(NODE)
assert NODE_PARTS[-1] == "motive (Tree.node l a r)" and len(NODE_PARTS) == 6
assert sum(p.startswith("motive") for p in NODE_PARTS[:-1]) == DECL[2].count("Tree α") - 1

ROWS = [
    (tex("Tree.rec : " + PARTS[0] + " → " + PARTS[1]), "ink"),
    (r"\to " + tex(LEAF), "series1"),
    (r"\to (" + tex(" → ".join(NODE_PARTS[:3])) + r" \to", "series2"),
    (r"\quad " + tex(" → ".join(NODE_PARTS[3:])) + ")", "series2"),
    (r"\to " + tex(PARTS[4] + " → " + PARTS[5]), "ink"),
]

H = 2.2
ALT = ("Top, the declaration of binary trees: inductive Tree of alpha, with the constructors leaf of type Tree alpha "
       "and node of type Tree alpha to alpha to Tree alpha to Tree alpha. Below, the type of Tree.rec, one part to a "
       "line: the implicit alpha and motive, the case motive Tree.leaf, the case for node with the arguments l, a "
       "and r, the hypotheses motive l and motive r and the result motive of Tree.node l a r, and last the tree t "
       "and motive t. An arrow on the left joins leaf to its case, and an arrow on the right joins node to its case.")


@figure("f7-indt-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    x0, dy = 0.4, 0.25
    ys = [H - 0.15 - i * dy for i in range(3)]
    cols = ["ink", "series1", "series2"]
    for y, line, col in zip(ys, DECL, cols):
        c.label((x0, y), tex(line), pos="right", gap=0, color=col, size="footnotesize")
    c.text((FULL - 0.05, ys[0]), "declaration", pos="left", size="scriptsize", color="muted")
    yr = [ys[2] - 0.45 - i * dy for i in range(len(ROWS))]
    for y, (s, col) in zip(yr, ROWS):
        c.label((x0, y), s, pos="right", gap=0, color=col, size="footnotesize")
    c.text((FULL - 0.05, yr[0] + 0.2), "recursor", pos="left", size="scriptsize", color="muted")
    xl = 0.18
    c.path([(x0 - 0.04, ys[1]), (xl, ys[1]), (xl, yr[1]), (x0 - 0.04, yr[1])], color="series1", width=0.7,
           arrow="->")
    xe = x0 + 1.1 * width(tex(DECL[2]), "footnotesize") + 0.06
    xw = x0 + 1.1 * max(width(ROWS[2][0], "footnotesize"), width(ROWS[3][0], "footnotesize")) + 0.06
    xr = max(xe, xw) + 0.12
    assert xr < FULL - 0.02
    c.path([(xe, ys[2]), (xr, ys[2]), (xr, yr[3]), (xw, yr[3])], color="series2", width=0.7, arrow="->")
