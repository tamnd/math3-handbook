"""D13, Chapter 3, fig:odm-realizer. The poset 2 + 1 (a < b, and c apart) and the realizer L1 = a b c, L2 = c a b.
Checked: both lists are linear extensions, and their intersection is the order of 2 + 1."""

from itertools import permutations

from mhb.figlib import figure

ELEMS = "abc"
LESS = {("a", "b")}
L1, L2 = "abc", "cab"


def is_ext(w):
    return sorted(w) == sorted(ELEMS) and all(w.index(x) < w.index(y) for x, y in LESS)


assert is_ext(L1) and is_ext(L2)
BOTH = {(x, y) for x, y in permutations(ELEMS, 2) if L1.index(x) < L1.index(y) and L2.index(x) < L2.index(y)}
assert BOTH == LESS

ALT = ("Left: the poset 2 + 1, a dot a with a line up to a dot b, and a dot c on its own. Middle: a column with the "
       "label L_1 and the dots a, b, c from bottom to top. Right: a column with the label L_2 and the dots c, a, b "
       "from bottom to top.")


@figure("d13-odm-realizer", size=(2.6, 1.9), aspect="equal", alt=ALT)
def realizer(c):
    c.segment((0, 0), (0, 1.2), color="ink", width=0.8)
    c.point((0, 0), label="a", pos="left", r=2.4)
    c.point((0, 1.2), label="b", pos="left", r=2.4)
    c.point((0.8, 0.6), label="c", pos="right", r=2.4)
    for k, (w, name) in enumerate([(L1, "L_1"), (L2, "L_2")]):
        x = 2.2 + 1.1 * k
        col = f"series{k + 1}"
        c.segment((x, 0), (x, 1.2), color=col, width=0.8)
        for i, e in enumerate(w):
            c.point((x, 0.6 * i), label=e, pos="right", r=2.4, color=col, lcolor="ink")
        c.label((x, -0.55), name, color=col)
