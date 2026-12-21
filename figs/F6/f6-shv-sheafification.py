"""F6, Chapter 12, fig:shv-sheafification. The constant presheaf on the span space and its sheafification.

(a) The constant presheaf P with P(U) = {0, 1} for U ≠ ∅ and P(∅) a point, with the identity maps as restrictions
between nonempty open sets. The sets have 1, 2, 2, 2 and 2 elements, and gluing fails for the cover of {a, b} by {a}
and {b}. (b) The sheafification P^# has 1, 2, 2, 4 and 2 elements. Here P^#({a, b}) is the set of all 4 pairs, while
P^#(X) = {0, 1}, since X is the smallest open set that contains c. The unit P → P^# is a bijection on each open set
except {a, b}.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

A, B, C = 1, 2, 4
X = A | B | C
OPENS = [0, A, B, A | B, X]
POINTS = [A, B, C]
SMALLEST = {x: min((u for u in OPENS if u & x), key=lambda u: bin(u).count("1")) for x in POINTS}
assert SMALLEST == {A: A, B: B, C: X}
P = {u: [0, 1] if u else [0] for u in OPENS}


def res(u, v, s):
    return s if v else 0


def sheafify(sets, res):
    """The families (s_x) over the points x of U, with s_x in P(U_x) for the smallest open set U_x that contains x,
    such that s_x restricts to s_y whenever y ∈ U_x."""
    out = {}
    for u in OPENS:
        pts = [x for x in POINTS if u & x]
        out[u] = [f for f in product(*[sets[SMALLEST[x]] for x in pts])
                  if all(res(SMALLEST[x], SMALLEST[y], f[i]) == f[j]
                         for i, x in enumerate(pts) for j, y in enumerate(pts) if SMALLEST[x] & y)]
    return out


def covers(u):
    inside = [v for v in OPENS if v & ~u == 0]
    for k in range(1 << len(inside)):
        fam = [inside[i] for i in range(len(inside)) if k >> i & 1]
        union = 0
        for v in fam:
            union |= v
        if union == u:
            yield fam


def is_sheaf(sets, res):
    for u in OPENS:
        for fam in covers(u):
            image = [tuple(res(u, v, s) for v in fam) for s in sets[u]]
            compatible = [f for f in product(*[sets[v] for v in fam])
                          if all(res(v, v & w, f[i]) == res(w, v & w, f[j])
                                 for i, v in enumerate(fam) for j, w in enumerate(fam))]
            if len(set(image)) != len(image) or sorted(set(image)) != sorted(compatible):
                return False
    return True


Q = sheafify(P, res)
assert [len(P[u]) for u in OPENS] == [1, 2, 2, 2, 2]
assert [len(Q[u]) for u in OPENS] == [1, 2, 2, 4, 2]
assert not is_sheaf(P, res)


def res_Q(u, v, f):
    """Restrict a family over the points of U to the points of V."""
    pts = [x for x in POINTS if u & x]
    return tuple(f[i] for i, x in enumerate(pts) if v & x)


assert is_sheaf(Q, res_Q)
unit = {u: [tuple(res(u, SMALLEST[x], s) for x in POINTS if u & x) for s in P[u]] for u in OPENS}
assert [u for u in OPENS if len(set(unit[u])) == len(Q[u])] == [0, A, B, X]
assert all(len(set(unit[u])) == len(unit[u]) for u in OPENS)    # the unit is injective everywhere

NAME = {0: r"\varnothing", A: r"\{a\}", B: r"\{b\}", A | B: r"\{a, b\}", X: r"X"}
ALT = ("Two copies of the diagram of the five open sets, with the arrows pointing downwards from X to the empty set. "
       "Left: the numbers 1, 2, 2, 2, 2 beside the sets P of the empty set, a, b, a b and X. Right: the numbers 1, "
       "2, 2, 4, 2 beside the sets of the sheafification, with the 4 at a b highlighted.")


def hasse(c, letter, sizes):
    d = Diagram(c)
    place = {X: (0.0, 2.1), A | B: (0.0, 1.4), A: (-1.0, 0.7), B: (1.0, 0.7), 0: (0.0, 0.0)}
    for u, p in place.items():
        d.obj(str(u), p, letter + "(" + NAME[u] + ")")
        hi = u == A | B
        c.label((p[0] + 0.62 + 0.12 * hi, p[1]), str(sizes[u]), pos="right", color="series5" if hi else "series1",
                size="scriptsize")
    for s, t in [(X, A | B), (A | B, A), (A | B, B), (A, 0), (B, 0)]:
        d.arr(str(s), str(t))


@figure("f6-shv-sheafification", size=(FULL, 2.0), panels=2, alt=ALT)
def sheafification(a, b):
    hasse(a, "P", {u: len(P[u]) for u in OPENS})
    a.caption = r"the constant presheaf $P$"
    hasse(b, r"P^{\#}", {u: len(Q[u]) for u in OPENS})
    b.caption = r"its sheafification $P^{\#}$"
