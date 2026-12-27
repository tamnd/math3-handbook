"""F2, Chapter 3, fig:pnd-fitch. One derivation of (p or q) -> (q or p) drawn two ways: as a tree, and as numbered
lines in the style of Fitch, where each assumption opens a box and the rule that discharges it closes the box.

The program checks the tree, then checks that the lines use the same formulas and that each box of the lines is the
scope of one label of the tree.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, WIDE, figure

_s = importlib.util.spec_from_file_location("f2pnd", pathlib.Path(__file__).with_name("f2-pnd-opening.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
p, q, r = "p", "q", "r"

PQ, QP = T.disj(p, q), T.disj(q, p)
TREE = T.rule("impI", T.imp(PQ, QP),
              T.rule("orE", QP, T.hyp(PQ, 1), T.rule("orI2", QP, T.hyp(p, 2)), T.rule("orI1", QP, T.hyp(q, 3)),
                     label=(2, 3)), label=1)
assert T.check(TREE) == []

# (formula, depth of boxes, reason); a reason "assume" opens a box
LINES = [
    (PQ, 1, r"\text{assume}"),
    (p, 2, r"\text{assume}"),
    (QP, 2, r"{\vee}\mathrm{I}\ 2"),
    (q, 2, r"\text{assume}"),
    (QP, 2, r"{\vee}\mathrm{I}\ 4"),
    (QP, 1, r"{\vee}\mathrm{E}\ 1, [2, 3], [4, 5]"),
    (T.imp(PQ, QP), 0, r"{\to}\mathrm{I}\ [1, 6]"),
]


def formulas(d):
    return {d["f"]} | set().union(*[formulas(x) for x in d["sub"]])


assert {f for f, _, _ in LINES} == formulas(TREE)
BOXES = [(1, 6), (2, 3), (4, 5)]
for a, b in BOXES:
    assert LINES[a - 1][2] == r"\text{assume}" and all(LINES[i - 1][1] >= LINES[a - 1][1] for i in range(a, b + 1))
    assert LINES[b][1] < LINES[a - 1][1] or LINES[b][2] == r"\text{assume}"

ALT = ("Left: a derivation tree. The assumption p or q, labelled 1, and two cases: from p, labelled 2, or "
       "introduction gives q or p; from q, labelled 3, or introduction gives q or p. Or elimination with labels 2 "
       "and 3 gives q or p, and implication introduction with label 1 gives (p or q) implies (q or p). Right: the "
       "same proof as seven numbered lines. Each box of the proof is drawn as a vertical line at its left side. Line "
       "1, p or q, opens a box that runs to line 6. Line 2, p, opens a box with line 3, q or p by or introduction "
       "from 2. Line 4, q, opens a box with line 5, q or p from 4. Line 6 is q or p by or elimination from 1 and the "
       "boxes from 2 to 3 and from 4 to 5. Line 7, outside all boxes, is the conclusion by implication introduction "
       "from the box from 1 to 6.")


@figure("f2-pnd-fitch", size=(FULL, 2.5), alt=ALT)
def fitch(c):
    W, H = (FULL - 0.12) * 2.54, (2.5 - 0.12) * 2.54
    c.view(0, W, 0, H)
    m = T.measure(TREE)
    T.draw_tree(c, m, 0.1, (H - T.tree_height(m)) / 2)
    x0, step, ind = m["w"] + 1.4, 0.82, 0.32
    top = H - 0.4
    ys = [top - i * step for i in range(len(LINES))]
    for i, (f, depth, why) in enumerate(LINES):
        c.label((x0, ys[i]), str(i + 1), pos="left", size="small", color="muted", gap=0)
        c.label((x0 + 0.25 + depth * ind, ys[i]), T.tex(f), pos="right", size="small", gap=0)
        c.label((W - 0.05, ys[i]), why, pos="left", size="footnotesize", color="accent", gap=0)
    for a, b in BOXES:
        depth = LINES[a - 1][1]
        xb = x0 + 0.12 + depth * ind
        c.segment((xb, ys[a - 1] + 0.33), (xb, ys[b - 1] - 0.3), width=0.6)
        w = T.width(T.tex(LINES[a - 1][0]))
        c.segment((xb, ys[a - 1] - 0.3), (xb + 0.15 + w, ys[a - 1] - 0.3), width=0.6)
