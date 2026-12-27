"""F8 Chapter 8, fig:omty-tree. A binary tree of formulas, four levels.

The node phi_s for a string s of length at most 3 stands at height -|s| and at the middle of the leaves below it.
The program checks that there are 1 + 2 + 4 + 8 = 15 nodes, that each node stands at the mean of its two children,
and that the leaves are evenly spaced.
"""

from itertools import product

from mhb.figlib import FULL, figure

DEPTH = 3
STEP = 1.0
NODES = ["".join(t) for d in range(DEPTH + 1) for t in product("01", repeat=d)]
LEAVES = [s for s in NODES if len(s) == DEPTH]
POS = {}
for i, s in enumerate(LEAVES):
    POS[s] = (i * STEP, -DEPTH)
for d in range(DEPTH - 1, -1, -1):
    for s in NODES:
        if len(s) == d:
            POS[s] = ((POS[s + "0"][0] + POS[s + "1"][0]) / 2, -d)

assert len(NODES) == 15 and len(LEAVES) == 8
assert all(abs(POS[s][0] - (POS[s + "0"][0] + POS[s + "1"][0]) / 2) < 1e-12 for s in NODES if len(s) < DEPTH)
assert all(abs(POS[b][0] - POS[a][0] - STEP) < 1e-12 for a, b in zip(LEAVES, LEAVES[1:]))

ALT = ("A binary tree with four levels. The root is phi empty. Each node phi s has two children below it, phi s0 on "
       "the left and phi s1 on the right, down to eight leaves phi 000 to phi 111. Dashed lines below the leaves "
       "show that the tree goes on.")


def name(s):
    return r"\varphi_{\emptyset}" if not s else rf"\varphi_{{{s}}}"


@figure("f8-omty-tree", size=(FULL * 0.8, 2.0), alt=ALT)
def tree(c):
    for s in NODES:
        if len(s) < DEPTH:
            for b in "01":
                c.segment(POS[s], POS[s + b], color="muted", width=0.6)
        else:
            for dx in (-0.18, 0.18):
                c.segment(POS[s], (POS[s][0] + dx, -DEPTH - 0.35), color="muted", width=0.5, dash="dashed")
    for s in NODES:
        c.point(POS[s], r=1.7, color="accent" if len(s) == 0 else "ink")
        if len(s) < DEPTH:
            c.label(POS[s], name(s), pos="left" if s.endswith("0") else "right", size="footnotesize", gap=4)
        else:
            c.label(POS[s], name(s), pos="left", size="scriptsize", gap=3)
