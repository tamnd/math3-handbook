"""D13, Chapter 5, fig:brk-down-sets. Left: the poset 2 + 1 with a < b and c apart. Right: its lattice of down-sets
J(2 + 1), six sets drawn as a grid of 3 x 2 points, the point (i, j) being the down-set with i elements of the chain
a < b and j elements of {c}. Checked: the six points are exactly the down-sets of 2 + 1, and the lines are exactly the
pairs D, E of down-sets with D a subset of E and |E| = |D| + 1."""

from itertools import combinations

from mhb.figlib import figure

ELEMS = "abc"
BELOW = {"a": "", "b": "a", "c": ""}


def is_down(s):
    return all(y in s for x in s for y in BELOW[x])


DOWN = [frozenset(s) for k in range(4) for s in combinations(ELEMS, k) if is_down(s)]
assert len(DOWN) == 6
COVERS = [(d, e) for d in DOWN for e in DOWN if d < e and len(e) == len(d) + 1]
assert len(COVERS) == 7

X0 = 2.6


def at(d):
    i = len(d & {"a", "b"})
    j = len(d & {"c"})
    return (X0 - 0.75 * i + 0.75 * j, 0.7 * (i + j))


def name(d):
    if not d:
        return r"\varnothing"
    return r"\{" + ", ".join(sorted(d)) + r"\}"


POSET = {"a": (0.0, 0.35), "b": (0.0, 1.35), "c": (0.8, 0.35)}

ALT = ("Left: three dots. Dot a with dot b above it, joined by a line, and dot c on its own beside a. Right: six dots "
       "in a tilted grid of three by two, labelled from the bottom: the empty set; the sets {a} and {c}; the sets "
       "{a, b} and {a, c}; the set {a, b, c} at the top. Lines join two sets when the upper one is the lower one with one more element.")


@figure("d13-brk-down-sets", size=(4.0, 2.1), aspect="equal", alt=ALT)
def draw(c):
    c.segment(POSET["a"], POSET["b"], width=0.6)
    for x, p in POSET.items():
        c.point(p, label=x, pos="left" if x != "c" else "right", r=2.0)
    for d, e in COVERS:
        c.segment(at(d), at(e), width=0.6, color="muted")
    for d in DOWN:
        i = len(d & {"a", "b"})
        j = len(d & {"c"})
        if i + j == 0:
            pos = "below"
        elif i + j == 3:
            pos = "above"
        elif (i, j) == (1, 0):
            pos = "below left"
        elif (i, j) == (1, 1):
            pos = "above right"
        elif i > j:
            pos = "left"
        else:
            pos = "right"
        c.point(at(d), label=name(d), pos=pos, r=2.0, size="scriptsize", halo=True)
