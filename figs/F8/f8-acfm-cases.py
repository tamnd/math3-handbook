"""F8, Chapter 5, fig:acfm-cases. The tree of calls of the elimination program for Exists x (a x^2 + b x + c = 0).

The program reads the answer of each point (a, b, c) of F_5^3 off the tree and checks that it is true exactly when the
polynomial is not a nonzero constant, which is when it has a root in an algebraically closed field. It also checks in
F_5 that a linear polynomial has a root and that a nonzero constant has none.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

P = 5
# node: (test variable, subtree if it is 0, subtree if it is not 0); a leaf is True or False
TREE = ("a", ("b", ("c", True, False), True), True)


def run(node, env):
    if isinstance(node, bool):
        return node
    name, if_zero, if_not = node
    return run(if_zero if env[name] == 0 else if_not, env)


for a, b, c in product(range(P), repeat=3):
    assert run(TREE, {"a": a, "b": b, "c": c}) == (a != 0 or b != 0 or c == 0)
    if a == 0 and b != 0:
        assert any((b * x + c) % P == 0 for x in range(P))
    if a == 0 and b == 0 and c != 0:
        assert not any(c % P == 0 for _ in range(P))

ALT = ("A tree of tests, read from the top. The root tests a = 0. If a is not 0 the answer is true. If a = 0 the next "
       "node tests b = 0; if b is not 0 the answer is true. If b = 0 the last node tests c = 0: if c = 0 the answer is "
       "true, and if c is not 0 it is false.")

NODES = {"a": (0.0, 0.0), "b": (-1.6, -1.2), "c": (-3.2, -2.4)}
LEAVES = [((1.6, -1.2), True, "a"), ((0.0, -2.4), True, "b"), ((-4.8, -3.6), True, "c"), ((-1.6, -3.6), False, "c")]
assert len(LEAVES) == 4


@figure("f8-acfm-cases", size=(FULL * 0.9, 2.5), alt=ALT)
def cases(cv):
    w, h = 0.62, 0.22
    for name, (x, y) in NODES.items():
        cv.rounded_rect(x - w, y - h, x + w, y + h, 0.1, color="accent", width=0.8, fill=tint("accent", 0.88))
        cv.label((x, y), f"{name} = 0 \\,?", pos="center", size="small")
    for (x, y), value, parent in LEAVES:
        fill = tint("accent", 0.7) if value else "white"
        cv.rounded_rect(x - 0.5, y - h, x + 0.5, y + h, 0.1, color="ink", width=0.6, fill=fill)
        cv.text((x, y), "true" if value else "false", size="small")
    edges = [("a", NODES["b"], "a = 0", True), ("a", LEAVES[0][0], r"a \neq 0", False),
             ("b", NODES["c"], "b = 0", True), ("b", LEAVES[1][0], r"b \neq 0", False),
             ("c", LEAVES[2][0], "c = 0", True), ("c", LEAVES[3][0], r"c \neq 0", False)]
    for name, (x1, y1), text, left in edges:
        x0, y0 = NODES[name]
        cv.arrow((x0 + (-0.3 if left else 0.3), y0 - h), (x1, y1 + h), color="ink", width=0.6)
        mid = ((x0 + x1) / 2, (y0 + y1) / 2)
        cv.label(mid, text, pos="above left" if left else "above right", size="footnotesize", color="accent")
