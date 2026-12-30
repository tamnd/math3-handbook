"""D13, Chapter 7, fig:ocx-dismantle. The poset of ex:ocx-dismantle with the covers a, b < c; a, b < d; c, d < e;
d < f, and the first three steps of its dismantling in the order f, c, a, b, e, d. Checked: the order is the
transitive closure of the covers; in each picture the marked element has exactly one upper cover or exactly one
lower cover in what is left, and so is each later element of the list; the order complex of the poset has the
f-vector 6, 11, 6 and reduced Euler characteristic -1 + 6 - 11 + 6 = 0."""

from itertools import combinations

from mhb.figlib import figure

COVERS = {("a", "c"), ("b", "c"), ("a", "d"), ("b", "d"), ("c", "e"), ("d", "e"), ("d", "f")}
ELTS = "abcdef"
LESS = set(COVERS)
for _ in ELTS:
    LESS |= {(x, z) for x, y in LESS for y2, z in LESS if y == y2}


def covers_in(sub):
    return {(x, y) for x, y in LESS if x in sub and y in sub
            and not any((x, z) in LESS and (z, y) in LESS for z in sub)}


def removable(x, sub):
    cov = covers_in(sub)
    return sum(1 for u, v in cov if u == x) == 1 or sum(1 for u, v in cov if v == x) == 1


ORDER = "fcabed"
left = set(ELTS)
STEPS = []
for x in ORDER:
    assert removable(x, left) or len(left) == 1, x
    STEPS.append((frozenset(left), x))
    left.discard(x)
assert covers_in(set(ELTS)) == COVERS

CHAINS = [s for k in (1, 2, 3, 4) for s in combinations(ELTS, k)
          if all((p, q) in LESS for p, q in combinations(s, 2))]
F = [sum(1 for s in CHAINS if len(s) == k) for k in (1, 2, 3, 4)]
assert F == [6, 11, 6, 0] and -1 + F[0] - F[1] + F[2] == 0

AT = {"a": (0.0, 0.0), "b": (1.0, 0.0), "c": (0.0, 1.0), "d": (1.0, 1.0), "e": (0.0, 2.0), "f": (1.0, 2.0)}
SHIFT = 2.15

ALT = ("Four pictures of a poset from left to right. The first has six elements: a and b at the bottom, c and d in "
       "the middle, e and f at the top. Lines join a and b to c and d, c and d to e, and d to f. The element f is "
       "marked. The second picture lacks f and marks c. The third lacks f and c and marks a. The fourth lacks f, c "
       "and a, so it has b, d and e in a chain, and marks b.")


@figure("d13-ocx-dismantle", size=(5.0, 1.6), aspect="equal", alt=ALT)
def draw(c):
    for k, (sub, mark) in enumerate(STEPS[:4]):
        dx = k * SHIFT

        def at(x):
            return (AT[x][0] + dx, AT[x][1])

        for x, y in covers_in(sub):
            c.segment(at(x), at(y), width=0.4, color="muted")
        for x in sorted(sub):
            m = x == mark
            c.point(at(x), label=x, pos="left" if AT[x][0] < 0.5 else "right", r=2.2 if m else 1.6,
                    color="accent" if m else "ink", lcolor="ink", size="scriptsize")
