"""F5, Chapter 4, fig:murec-code-tree. A Mathlib code as a tree, with encodeCode at each node.

The code prec Code.id (comp succ (comp right right)) of Nat.Partrec.Code, where Code.id = pair left right. Each node
carries its number under Nat.Partrec.Code.encodeCode (f5kit.encode_code, after Mathlib): left 2, right 3, succ 1,
pair left right 48, comp right right 66, comp succ (comp right right) 17434, and the root 1215777621. The program
checks these numbers, and that eval on Nat.pair 3 4 = 19 gives 7 = 3 + 4, as in sec:murec-mathlib.
"""

from f5kit import code_eval, encode_code, nat_pair

from mhb.figlib import FULL, figure, tint

LEFT, RIGHT, SUCC = ("left",), ("right",), ("succ",)
ID = ("pair", LEFT, RIGHT)
RR = ("comp", RIGHT, RIGHT)
STEP = ("comp", SUCC, RR)
ROOT = ("prec", ID, STEP)
assert [encode_code(t) for t in (LEFT, RIGHT, SUCC, ID, RR, STEP, ROOT)] == [2, 3, 1, 48, 66, 17434, 1215777621]
assert nat_pair(3, 4) == 19 and code_eval(ROOT, 19) == 7
assert all(code_eval(ID, nat_pair(a, 0)) == nat_pair(a, 0) for a in range(20))
assert all(code_eval(ROOT, nat_pair(a, n)) == a + n for a in range(8) for n in range(8))

ALT = ("A tree with the root prec, numbered 1215777621. Its left child is pair, numbered 48, with the leaves left "
       "(2) and right (3); this is Code.id. Its right child is comp, numbered 17434, with the children succ (1) and "
       "a second comp, numbered 66, whose leaves are right (3) and right (3). Below the tree: eval on Nat.pair 3 4 = "
       "19 gives 7.")

# (label, code, x, y, parent index)
NODES = [
    ("prec", ROOT, 3.0, 1.2, None),
    ("pair", ID, 1.4, 0.55, 0),
    ("comp", STEP, 4.4, 0.55, 0),
    ("left", LEFT, 0.8, -0.1, 1),
    ("right", RIGHT, 2.0, -0.1, 1),
    ("succ", SUCC, 3.7, -0.1, 2),
    ("comp", RR, 5.1, -0.1, 2),
    ("right", RIGHT, 4.6, -0.75, 6),
    ("right", RIGHT, 5.6, -0.75, 6),
]


@figure("f5-murec-code-tree", size=(FULL, 2.4), alt=ALT)
def code_tree(c):
    c.view(-0.2, 6.6, -1.3, 1.5)
    for name, t, x, y, par in NODES:
        if par is not None:
            px, py = NODES[par][2], NODES[par][3]
            c.path([(px, py - 0.14), (x, y + 0.14)], width=0.5, color="muted")
    for name, t, x, y, par in NODES:
        root = par is None
        c.rounded_rect(x - 0.33, y - 0.14, x + 0.33, y + 0.14, 0.06, color="accent" if root else "ink", width=0.5,
                       fill=tint("accent", 0.88) if root else "white")
        c.label((x, y), rf"\texttt{{{name}}}", pos="center", size="scriptsize")
        c.label((x + 0.33, y), f"{encode_code(t)}", pos="right", size="tiny", color="accent")
    c.text((1.4, 0.82), "Code.id", pos="left", size="tiny", color="muted")
    c.label((0.0, -1.15), r"\texttt{eval}\ (\texttt{Nat.pair 3 4} = 19) = 7", pos="right", size="footnotesize")
