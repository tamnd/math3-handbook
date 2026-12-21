"""F7, Chapter 13, fig:tstr-aczel. Three sets as well-founded trees, in Aczel's interpretation.

A tree is a pair (index type, list of subtrees), as sup A f of eq:tstr-aczel-v: the branches of the root are indexed
by the members of A, and the branch a leads to the tree f a. TREES lists the empty set, {empty} and
{empty, {empty}} in this form, with the index types bot, Unit and Bool. The program checks that each index type has as
many members as the root has branches, and that the trees have depths 0, 1 and 2.
"""

from mhb.figlib import FULL, figure

EMPTY = ("bot", [])
ONE = ("Unit", [("()", EMPTY)])
TWO = ("Bool", [("false", EMPTY), ("true", ONE)])
TREES = [(r"\emptyset", EMPTY), (r"\{\emptyset\}", ONE), (r"\{\emptyset, \{\emptyset\}\}", TWO)]
SIZE = {"bot": 0, "Unit": 1, "Bool": 2}
SHOW = {"bot": "index type $\\bot$", "Unit": "index type Unit", "Bool": "index type Bool"}


def depth(t):
    return 1 + max((depth(s) for _, s in t[1]), default=-1)


def ok(t):
    return SIZE[t[0]] == len(t[1]) and all(ok(s) for _, s in t[1])


assert all(ok(t) for _, t in TREES) and [depth(t) for _, t in TREES] == [0, 1, 2]

H = 2.3
DY = 0.62
TOP = 1.75
ALT = ("Three trees with the root at the top. The empty set is a root with no branches, indexed by the empty type. The "
       "set containing the empty set is a root with one branch, indexed by the unit type, to a leaf. The set of the "
       "empty set and the set containing it is a root with two branches, indexed by Bool: false leads to a leaf, and "
       "true leads to a node with one branch to a leaf.")


def draw(c, t, x, y, spread):
    c.point((x, y), color="series1", r=2.0)
    n = len(t[1])
    for k, (lab, s) in enumerate(t[1]):
        xs = x + (k - (n - 1) / 2) * spread
        c.segment((x, y), (xs, y - DY), color="ink", width=0.6)
        c.text(((x + xs) / 2 + (0.06 if xs >= x else -0.06), y - DY / 2), lab, pos="right" if xs >= x else "left",
               size="scriptsize", color="muted")
        draw(c, s, xs, y - DY, spread / 2)


@figure("f7-tstr-aczel", size=(FULL, H), alt=ALT)
def aczel(c):
    c.view(0, FULL, 0, H)
    for (name, t), x in zip(TREES, (0.7, 2.3, 4.1)):
        draw(c, t, x, TOP, 0.9)
        c.label((x, TOP + 0.3), name, pos="center", size="scriptsize")
        c.text((x, 0.12), SHOW[t[0]], size="scriptsize", color="muted")
