"""D13, Chapter 1, fig:dlw-galvin. The two cases of Galvin's induction on the poset P' of ex:dlw-galvin, with
b1 < b2 < b3 < c2 and c1 < b3, and a new maximal element a. Checked: the maximum antichains of P', the elements
x_1 = b2 and x_2 = c1 of the proof, the case that each choice of a falls in, the antichain {b2, c1, a} in Case 1,
and in Case 2 that K is a chain and the rest is a chain."""

from itertools import combinations

from mhb.figlib import figure

BASE = [("b1", "b2"), ("b2", "b3"), ("b3", "c2"), ("c1", "b3")]


def closure(pairs):
    out = set(pairs)
    while True:
        new = {(x, w) for x, y in out for z, w in out if y == z} - out
        if not new:
            return out
        out |= new


def antichains(elems, less, k):
    return [set(s) for s in combinations(elems, k)
            if not any((x, y) in less or (y, x) in less for x, y in combinations(s, 2))]


def chain(s, less):
    return all((x, y) in less or (y, x) in less for x, y in combinations(s, 2))


ELEMS = ["b1", "b2", "b3", "c1", "c2"]
LESS0 = closure(BASE)
assert not antichains(ELEMS, LESS0, 3)
assert antichains(ELEMS, LESS0, 2) == [{"b1", "c1"}, {"b2", "c1"}]
C1, C2 = ["b1", "b2", "b3"], ["c1", "c2"]
X = [max((x for x in C if any(x in A for A in antichains(ELEMS, LESS0, 2))), key=C.index) for C in (C1, C2)]
assert X == ["b2", "c1"]

CASES = {1: BASE + [("b1", "a")], 2: BASE + [("b2", "a")]}
LESS = {k: closure(v) for k, v in CASES.items()}
ALL = ELEMS + ["a"]
assert not any(("a", y) in LESS[k] for k in LESS for y in ALL)                  # a is maximal
assert not any((x, "a") in LESS[1] for x in X)                                  # Case 1
assert ("b2", "a") in LESS[2]                                                   # Case 2, with x_1 = b2
assert {"b2", "c1", "a"} in antichains(ALL, LESS[1], 3)
K = ["b1", "b2", "a"]
REST = ["c1", "b3", "c2"]
assert chain(K, LESS[2]) and chain(REST, LESS[2]) and not antichains(ALL, LESS[2], 3)

AT = {"b1": (0, 0), "b2": (0, 1), "b3": (0, 2), "c2": (0, 3), "c1": (1, 1)}
A_AT = {1: (-1, 1), 2: (-1, 2)}
NAME = {"b1": "b_1", "b2": "b_2", "b3": "b_3", "c1": "c_1", "c2": "c_2", "a": "a"}

ALT = ("Two panels, each a Hasse diagram. In both, b1, b2, b3 and c2 stand in a column from bottom to top, and c1 "
       "stands to the right of b2 with a line up to b3. Left, Case 1: a stands to the left of b2 with a line down to "
       "b1, and a dashed ring goes around the row a, b2, c1. The chain b1, b2, b3 is in one color, c1 and c2 in a "
       "second color, and a in a third. Right, Case 2: a stands to the left of b3 with a line down to b2. The chain "
       "b1, b2, a is in one color with thick lines, and the chain c1, b3, c2 is in a second color with thick lines.")


@figure("d13-dlw-galvin", size=(4.6, 2.4), panels=2, aspect="equal", alt=ALT)
def galvin(left, right):
    for k, c in ((1, left), (2, right)):
        at = dict(AT, a=A_AT[k])
        covers = CASES[k]
        if k == 1:
            color = {**{x: "series1" for x in C1}, **{x: "series2" for x in C2}, "a": "series3"}
            thick = {("b1", "b2"), ("b2", "b3")}
        else:
            color = {**{x: "series1" for x in K}, **{x: "series2" for x in REST}}
            thick = {("b1", "b2"), ("b2", "a"), ("c1", "b3"), ("b3", "c2")}
        for x, y in covers:
            if (x, y) in thick:
                c.segment(at[x], at[y], color=color[x], width=1.6)
            else:
                c.segment(at[x], at[y], color="muted", width=0.6)
        if k == 1:
            c.rounded_rect(-1.5, 0.72, 1.5, 1.28, 0.28, color="ink", width=0.6, dash="dashed")
        for x, p in at.items():
            c.point(p, label=NAME[x], pos="left" if x in ("a", "b3") else "right", color=color[x], lcolor="ink", r=2.4,
                    halo=True)
        c.text((0, -0.75), f"Case {k}", size="footnotesize")
