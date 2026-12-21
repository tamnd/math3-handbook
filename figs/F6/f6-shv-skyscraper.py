"""F6, Chapter 12, fig:shv-skyscraper. Skyscraper sheaves.

(a) The skyscraper sheaf at 0 on ℝ with the value A: F(U) = A when 0 ∈ U, and F(U) is a point when 0 ∉ U. Its stalk
is A at 0 and a point at each x ≠ 0. (b) The skyscraper sheaf at a on the span space, with |A| = 3. The sets
F(∅), F({a}), F({b}), F({a, b}), F(X) have 1, 3, 1, 3 and 3 elements. The stalks are A at a and at c, and a point at
b, since the closure of {a} is {a, c}.
"""

from itertools import product

from mhb.figlib import FULL, figure

A, B, C = 1, 2, 4
X = A | B | C
OPENS = [0, A, B, A | B, X]
POINTS = [A, B, C]
VALUE = [0, 1, 2]                                                    # the set A with 3 elements
F = {u: VALUE if u & A else [0] for u in OPENS}


def res(u, v, s):
    return s if v & A else 0


def is_sheaf():
    for u in OPENS:
        inside = [v for v in OPENS if v & ~u == 0]
        for k in range(1 << len(inside)):
            fam = [inside[i] for i in range(len(inside)) if k >> i & 1]
            union = 0
            for v in fam:
                union |= v
            if union != u:
                continue
            image = [tuple(res(u, v, s) for v in fam) for s in F[u]]
            compatible = [f for f in product(*[F[v] for v in fam])
                          if all(res(v, v & w, f[i]) == res(w, v & w, f[j])
                                 for i, v in enumerate(fam) for j, w in enumerate(fam))]
            if len(set(image)) != len(image) or sorted(set(image)) != sorted(compatible):
                return False
    return True


assert is_sheaf()
assert [len(F[u]) for u in OPENS] == [1, 3, 1, 3, 3]
smallest = {x: min((u for u in OPENS if u & x), key=lambda u: bin(u).count("1")) for x in POINTS}
stalks = {x: len(F[smallest[x]]) for x in POINTS}                    # the stalk is F at the smallest open set
assert stalks == {A: 3, B: 1, C: 3}
closure = X & ~max(u for u in OPENS if not u & A)                    # the complement of the largest open set without a
assert closure == A | C and all((stalks[x] == 3) == bool(closure & x) for x in POINTS)
for x in [0.5, -0.1, 2.0, 1e-6]:                                     # on ℝ: (x - |x|/2, x + |x|/2) misses 0
    assert not (x - abs(x) / 2 < 0 < x + abs(x) / 2)

ALT = ("Left: the real line with a column of three dots above 0, and two intervals under it, one around 0 marked "
       "A and one to the right of 0 marked with a single point. Right: the points a, b and c in a row, with a "
       "column of three dots above a and above c and a single dot above b.")


@figure("f6-shv-skyscraper", size=(FULL, 1.8), panels=2, alt=ALT)
def skyscraper(a, b):
    a.segment((-2.2, 0.0), (2.2, 0.0), color="ink")
    a.tick((0, 0))
    a.label((0, 0), "0", pos="below", size="scriptsize")
    for i in range(3):
        a.point((0, 0.35 + 0.3 * i), color="series1")
    a.segment((-1.0, -0.55), (1.0, -0.55), color="series1", width=2.0)
    a.label((-1.0, -0.55), "A", pos="left", color="series1", size="scriptsize")
    a.segment((0.5, -0.85), (2.0, -0.85), color="series2", width=2.0)
    a.label((2.0, -0.85), r"\{\ast\}", pos="right", color="series2", size="scriptsize")
    a.caption = r"the skyscraper at $0$ on $\mathbb{R}$"
    for k, (x, name) in enumerate(zip(POINTS, "abc")):
        b.point((1.2 * k, 0.0), color="ink")
        b.label((1.2 * k, 0.0), name, pos="below", size="small")
        for i in range(stalks[x]):
            b.point((1.2 * k, 0.4 + 0.3 * i), color="series1" if stalks[x] == 3 else "muted")
    b.caption = r"the stalks of $a_\ast A$ on the span space"
