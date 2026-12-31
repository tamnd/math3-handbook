"""A14, Chapter 7, fig:hsp-term-tree. The group term x (y^-1 z) as a tree, with the value of each node in the group
Z/5, written additively, at x = 1, y = 2, z = 4. Checked: the values are computed from the leaves up as in
lem:hsp-term-universal, y^-1 = 3, y^-1 z = 2 and the root is 3, and the root agrees with the term operation
(a, b, c) -> a - b + c."""

from mhb.figlib import figure

N = 5
ENV = {"x": 1, "y": 2, "z": 4}
TERM = ("mul", "x", ("mul", ("inv", "y"), "z"))


def value(t):
    if isinstance(t, str):
        return ENV[t]
    if t[0] == "inv":
        return (-value(t[1])) % N
    return (value(t[1]) + value(t[2])) % N


assert value(("inv", "y")) == 3
assert value(("mul", ("inv", "y"), "z")) == 2
assert value(TERM) == 3 == (ENV["x"] - ENV["y"] + ENV["z"]) % N

ALT = ("A tree with the root at the top, a product node with the value 3. Its left child is the leaf x with the value "
       "1. Its right child is a product node with the value 2, whose children are an inverse node with the value 3 "
       "and the leaf z with the value 4. The inverse node has one child, the leaf y with the value 2.")

NODES = {"root": ((1.5, 2.4), r"\cdot", 3), "x": ((0.6, 1.6), "x", 1), "mid": ((2.4, 1.6), r"\cdot", 2),
         "inv": ((1.8, 0.8), r"{}^{-1}", 3), "z": ((3.0, 0.8), "z", 4), "y": ((1.8, 0.0), "y", 2)}
EDGES = [("root", "x"), ("root", "mid"), ("mid", "inv"), ("mid", "z"), ("inv", "y")]
assert NODES["root"][2] == value(TERM) and NODES["mid"][2] == value(TERM[2]) and NODES["inv"][2] == value(TERM[2][1])
assert all(NODES[v][2] == ENV[v] for v in ENV)


def shorten(p, q, d=0.2):
    (x0, y0), (x1, y1) = p, q
    L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    return (x0 + d * ux, y0 + d * uy), (x1 - d * ux, y1 - d * uy)


@figure("a14-hsp-term-tree", size=(3.2, 2.0), alt=ALT)
def tree(c):
    for a, b in EDGES:
        p, q = shorten(NODES[a][0], NODES[b][0])
        c.segment(p, q, color="muted")
    for (x, y), sym, val in NODES.values():
        c.label((x, y), sym, pos="center")
        c.label((x + 0.25, y), str(val), pos="right", color="accent", size="scriptsize")
