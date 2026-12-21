"""F6, Chapter 11, fig:kan-coend. The cowedge condition, and the coend of the hom functor of B S_3.

(a) A cowedge of H : C^op × C → E is a family w_c : H(c, c) → e such that w_c ∘ H(f, c) = w_{c'} ∘ H(c', f) for
each f : c → c'. The coend is the universal cowedge. (b) For C = B S_3 and H the hom functor, H(∗, ∗) = S_3, and f
acts by x ↦ x f and by x ↦ f x. The coend is S_3 up to x f ~ f x, the set of conjugacy classes: 3 classes, with 1, 2
and 3 elements. The program computes the classes, and the end, the set of the elements a with f a = a f for all f.
The end has 1 element, since the center of S_3 is {1}.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

from _f6 import Diagram, Perm

G = [Perm(p) for p in permutations((1, 2, 3))]
e = Perm.identity(3)

parent = {x: x for x in G}


def find(x):
    while parent[x] != x:
        x = parent[x]
    return x


for x in G:
    for f in G:                                                # H(f, ∗)(x) = x f is glued to H(∗, f)(x) = f x
        parent[find(x * f)] = find(f * x)
classes = {}
for x in G:
    classes.setdefault(find(x), []).append(x)
conj = {frozenset(g * x * g.inv() for g in G) for x in G}
assert {frozenset(c) for c in classes.values()} == conj
assert len(conj) == 3 and sorted(len(c) for c in conj) == [1, 2, 3]
end = [a for a in G if all(f * a == a * f for f in G)]       # the families (a) with H(1, f)(a) = H(f, 1)(a)
assert end == [e]


def cycles(p):
    """The cycle notation of a permutation, as TeX."""
    seen, out = set(), []
    for i in range(1, 4):
        if i not in seen and p[i - 1] != i:
            c, j = [], i
            while j not in seen:
                seen.add(j)
                c.append(str(j))
                j = p[j - 1]
            out.append("(" + r"\,".join(c) + ")")
    return "".join(out) or "1"


ORDERED = sorted(conj, key=len)
assert [cycles(x) for x in sorted(ORDERED[0])] == ["1"]
assert sorted(cycles(x) for x in ORDERED[1]) == [r"(1\,2\,3)", r"(1\,3\,2)"]
assert sorted(cycles(x) for x in ORDERED[2]) == [r"(1\,2)", r"(1\,3)", r"(2\,3)"]

ALT = ("Left: a commuting square. H of c prime and c at the top left maps by H of f and c to H of c and c at the top "
       "right, and by H of c prime and f to H of c prime and c prime at the bottom left. Both map to the coend at the "
       "bottom right, by w c and w c prime. Right: the six permutations of 1, 2, 3 in three boxes: the identity, the "
       "two 3-cycles, and the three transpositions.")


@figure("f6-kan-coend", size=(FULL, 1.9), panels=2, alt=ALT)
def coend_fig(a, b):
    d = Diagram(a, size="small", label_size="scriptsize")
    d.obj("A", (0.0, 1.2), r"H(c', c)")
    d.obj("B", (2.3, 1.2), r"H(c, c)")
    d.obj("C", (0.0, 0.0), r"H(c', c')")
    d.obj("E", (2.3, 0.0), r"\int^{c} H(c, c)")
    d.arr("A", "B", r"H(f, c)")
    d.arr("A", "C", r"H(c', f)", side="right")
    d.arr("B", "E", r"w_c")
    d.arr("C", "E", r"w_{c'}", side="right")
    a.caption = r"a cowedge"
    x = 0.0
    for k, cl in enumerate(ORDERED):
        names = sorted(cycles(p) for p in cl)
        w = 0.75 * len(names)
        b.rounded_rect(x, 0.2, x + w, 1.0, 0.08, color="accent" if k == 0 else "muted")
        for i, n in enumerate(names):
            b.label((x + 0.375 + 0.75 * i, 0.6), n, pos="center", size="scriptsize")
        x += w + 0.2
    b.caption = r"$\int^{\ast} S_3$: the conjugacy classes"
