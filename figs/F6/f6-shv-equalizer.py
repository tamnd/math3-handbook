"""F6, Chapter 12, fig:shv-equalizer. The sheaf condition as an equalizer.

(a) For a cover of U by open sets U_i, the map e : F(U) → ∏ F(U_i) restricts a section to each U_i, and the two maps
p, q : ∏ F(U_i) ⇉ ∏ F(U_i ∩ U_j) restrict the i-th and the j-th entry to U_i ∩ U_j. F is a sheaf when e is an
equalizer of p and q for each cover. (b) The cover of {a, b} by {a} and {b} in the span space. Since {a} ∩ {b} = ∅,
all 4 pairs are compatible. For the presheaf F of open subsets, e is a bijection onto them. For the constant presheaf P
with the value {0, 1}, e hits only the 2 pairs (0, 0) and (1, 1).
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

A, B, C = 1, 2, 4
X = A | B | C
OPENS = [0, A, B, A | B, X]
COVER = [A, B]


def families(sets, res, cover):
    """The families (s_i) in ∏ F(U_i) with s_i and s_j equal on U_i ∩ U_j: the equalizer of p and q."""
    pairs = [(i, v, j, w) for i, v in enumerate(cover) for j, w in enumerate(cover)]
    return [f for f in product(*[sets[v] for v in cover])
            if all(res(v, v & w, f[i]) == res(w, v & w, f[j]) for i, v, j, w in pairs)]


F = {u: [w for w in OPENS if w & ~u == 0] for u in OPENS}           # the presheaf of open subsets


def res_F(u, v, w):
    return w & v


P = {u: [0, 1] if u else [0] for u in OPENS}                         # the constant presheaf, a point on ∅


def res_P(u, v, s):
    return s if v else 0


for sets, res, size in [(F, res_F, 4), (P, res_P, 2)]:
    fam = families(sets, res, COVER)
    image = {tuple(res(A | B, v, s) for v in COVER) for s in sets[A | B]}
    assert len(fam) == 4 and image <= set(fam) and len(image) == len(sets[A | B]) == size
assert {tuple(res_P(A | B, v, s) for v in COVER) for s in P[A | B]} == {(0, 0), (1, 1)}

ALT = ("Left: F of U, an arrow e to the product of the F of U i, and two parallel arrows p and q from it to the "
       "product of the F of the intersections. Right: two pictures of dots. In the first, four dots on the left "
       "go by arrows to four dots on the right, one each. In the second, two dots 0 and 1 on the left go to the "
       "pairs 0 0 and 1 1 among the four pairs on the right; the pairs 0 1 and 1 0 are hit by no arrow.")


@figure("f6-shv-equalizer", size=(FULL, 1.8), panels=2, alt=ALT)
def equalizer(a, b):
    d = Diagram(a)
    d.obj("U", (0.0, 0.0), r"F(U)")
    d.obj("P", (1.9, 0.0), r"\prod F(U_i)")
    d.obj("Q", (4.3, 0.0), r"\prod F(U_i \cap U_j)")
    d.arr("U", "P", "e")
    d.arr("P", "Q", "p", shift=0.09)
    d.arr("P", "Q", "q", side="right", shift=-0.09)
    a.caption = r"$e$ is an equalizer of $p$ and $q$"
    pairs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for k, (title, left) in enumerate([("F", [(0, 0), (0, 1), (1, 0), (1, 1)]), ("P", [(0, 0), (1, 1)])]):
        x0 = 2.4 * k
        e = Diagram(b, size="scriptsize")
        b.label((x0 + 0.6, 2.0), title, pos="center", color="muted", size="small")
        for i, s in enumerate(left):
            y = 1.5 - 0.5 * i if k == 0 else 1.25 - 0.75 * i
            e.obj("s%d" % i, (x0, y), "", dot=True)
            if k == 1:
                b.label((x0 - 0.1, y), str(s[0]), pos="left", size="scriptsize")
        for j, t in enumerate(pairs):
            e.obj("t%d" % j, (x0 + 1.2, 1.5 - 0.5 * j), "", dot=True, color="ink" if t in left else "series5")
            b.label((x0 + 1.3, 1.5 - 0.5 * j), "(%d, %d)" % t, pos="right", size="scriptsize")
        for i, s in enumerate(left):
            e.arr("s%d" % i, "t%d" % pairs.index(s), color="series3" if k == 0 else "series1")
    b.caption = r"the cover of $\{a, b\}$ by $\{a\}$ and $\{b\}$"
