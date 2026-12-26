"""F9, Chapter 12, fig:fpax-syntax. The derivation of "no set contains all sets" as a tree, checked by the rules."""

from mhb.figlib import FULL, figure, tint

FLS = ("fls",)


def neg(f):
    return ("imp", f, FLS)


def ren(f, r):
    """Rename the variable i of f to r(i). A quantifier keeps its own variable 0."""
    if f[0] == "mem":
        return ("mem", r(f[1]), r(f[2]))
    if f[0] == "imp":
        return ("imp", ren(f[1], r), ren(f[2], r))
    if f[0] == "all":
        return ("all", ren(f[1], lambda i: 0 if i == 0 else r(i - 1) + 1))
    return f


def inst(f, k):
    return ren(f, lambda i: k if i == 0 else i - 1)


NOT_SELF = ("all", neg(("mem", 0, 0)))              # for each x, not x in x
ALL_IN = ("all", ("mem", 0, 1))                     # for each y, y in x, where x is the variable 0 outside
TREE = ("allI", (("impI", (("impE", (("allE", (("ax", (), NOT_SELF),), neg(("mem", 0, 0))),
                                     ("allE", (("ax", (), ALL_IN),), ("mem", 0, 0))), FLS),), neg(ALL_IN)),),
        ("all", neg(ALL_IN)))


def check(node, context):
    rule, kids, f = node
    if rule == "ax":
        return f in context
    if rule == "allI":
        lifted = {ren(g, lambda i: i + 1) for g in context}
        return f == ("all", kids[0][2]) and check(kids[0], lifted)
    if rule == "impI":
        return f[0] == "imp" and kids[0][2] == f[2] and check(kids[0], context | {f[1]})
    if rule == "allE":
        g = kids[0][2]
        return g[0] == "all" and any(inst(g[1], k) == f for k in range(3)) and check(kids[0], context)
    if rule == "impE":
        return kids[0][2] == ("imp", kids[1][2], f) and all(check(k, context) for k in kids)
    return False


assert check(TREE, {NOT_SELF})
assert not check(TREE, set())

PLACES = [      # words of the node, place, rule
    (r"\forall x\, \neg\, x \in x", (-3.0, 4.4), "ax"),
    (r"\forall y\; y \in x", (3.0, 4.4), "ax"),
    (r"\neg\, x \in x", (-3.0, 3.3), "allE"),
    (r"x \in x", (3.0, 3.3), "allE"),
    (r"\bot", (0, 2.2), "impE"),
    (r"\neg\, \forall y\; y \in x", (0, 1.1), "impI"),
    (r"\forall x\, \neg\, \forall y\; y \in x", (0, 0), "allI"),
]
EDGES = [(0, 2), (1, 3), (2, 4), (3, 4), (4, 5), (5, 6)]


def rules(node):
    return [node[0]] + [r for k in node[1] for r in rules(k)]


assert sorted(rules(TREE)) == sorted(r for _, _, r in PLACES)

ALT = ("A derivation as a tree with seven boxes. Two leaves at the top have the rule ax: on the left for each x, not x "
       "in x, and on the right for each y, y in x. Below each leaf is a box with the rule allE: not x in x on the "
       "left, and x in x on the right. The two boxes meet in a box with the sign for a contradiction and the rule "
       "impE. Below it is not for each y, y in x, with the rule impI. The box at the bottom is for each x, not for "
       "each y, y in x, with the rule allI.")


@figure("f9-fpax-syntax", size=(FULL * 0.85, 2.8), alt=ALT)
def derivation(c):
    w, h = 1.65, 0.3
    for i, j in EDGES:
        (x, y), (u, v) = PLACES[i][1], PLACES[j][1]
        c.segment((x, y - h), (u if x == u else u + (0.55 if x > u else -0.55), v + h), color="ink", width=0.8)
    for words, (x, y), rule in PLACES:
        c.polygon([(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)], color="ink", width=0.8,
                  fill=tint("accent", 0.88) if rule == "ax" else "white")
        c.label((x, y), words, pos="center", size="footnotesize")
        c.text((x + w, y), rule, pos="right", size="scriptsize", gap=5, color="accent")
