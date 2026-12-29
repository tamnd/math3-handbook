"""D13, Chapter 5, fig:brk-maps. Left: the map f from the antichain {1, 2, 3, 4} onto 2 + 1 (a < b, c), with
f(1) = a, f(2) = b, f(3) = f(4) = c, drawn as arrows. Right: the lattice J(2 + 1), each down-set D labelled with its
preimage f*(D). Checked: f keeps the order, the six labels are exactly the preimages of the six down-sets of 2 + 1,
they are closed under union and intersection, and the lines are exactly the covers of J(2 + 1)."""

from itertools import combinations

from mhb.figlib import FULL, figure

Q = "abc"
BELOW = {"a": "", "b": "a", "c": ""}
F = {1: "a", 2: "b", 3: "c", 4: "c"}


def is_down(s):
    return all(y in s for x in s for y in BELOW[x])


DOWN = [frozenset(s) for k in range(4) for s in combinations(Q, k) if is_down(s)]
COVERS = [(d, e) for d in DOWN for e in DOWN if d < e and len(e) == len(d) + 1]
PRE = {d: frozenset(p for p in F if F[p] in d) for d in DOWN}
IMG = set(PRE.values())
assert len(IMG) == 6
assert all(u | v in IMG and u & v in IMG for u in IMG for v in IMG)
assert sorted(map(sorted, IMG)) == [[], [1], [1, 2], [1, 2, 3, 4], [1, 3, 4], [3, 4]]

PP = {1: (0.0, 0.0), 2: (0.7, 0.0), 3: (1.4, 0.0), 4: (2.1, 0.0)}
QP = {"a": (0.0, 1.2), "b": (0.7, 2.1), "c": (1.75, 1.2)}
QPOS = {"a": "left", "b": "above", "c": "right"}

X0 = 4.9


def at(d):
    i = len(d & {"a", "b"})
    j = len(d & {"c"})
    return (X0 - 0.75 * i + 0.75 * j, 0.7 * (i + j))


POS = {(0, 0): "below", (1, 0): "below left", (2, 0): "left", (0, 1): "right", (1, 1): "above right",
       (2, 1): "above"}


def name(s):
    if not s:
        return r"\varnothing"
    return r"\{" + ", ".join(str(x) for x in sorted(s)) + r"\}"


ALT = ("Left: four dots 1, 2, 3, 4 in a row at the bottom, and above them the poset with a below b and c on its own. "
       "Arrows go from 1 to a, from 2 to b, and from 3 and 4 to c. Right: the six down-sets of the upper poset, "
       "drawn as a tilted grid of three by two dots. Each dot carries the set of the numbers that the map sends into "
       "it: from the bottom, the empty set; {1} and {3, 4}; {1, 2} and {1, 3, 4}; {1, 2, 3, 4} at the top.")


@figure("d13-brk-maps", size=(FULL, 2.3), aspect="equal", alt=ALT)
def draw(c):
    c.segment(QP["a"], QP["b"], width=0.6)
    for p, q in F.items():
        (x0, y0), (x1, y1) = PP[p], QP[q]
        t = 1 - 0.12 / ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        c.arrow((x0, y0), (x0 + t * (x1 - x0), y0 + t * (y1 - y0)), color="muted", width=0.5)
    for p, at_p in PP.items():
        c.point(at_p, label=str(p), pos="below", r=2.0)
    for q, at_q in QP.items():
        c.point(at_q, label=q, pos=QPOS[q], r=2.0)
    c.label((1.05, 0.6), "f", pos="center", size="small")
    for d, e in COVERS:
        c.segment(at(d), at(e), width=0.6, color="muted")
    for d in DOWN:
        ij = (len(d & {"a", "b"}), len(d & {"c"}))
        c.point(at(d), label=name(PRE[d]), pos=POS[ij], r=2.0, size="scriptsize", halo=True)
