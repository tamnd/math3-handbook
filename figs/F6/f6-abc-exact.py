"""F6, Chapter 9, fig:abc-exact. Short exact sequences of finite abelian groups, where the order of the middle group is the product of the orders of the outer groups.

(a) The sequence 0 → Z/4 → Z/12 → Z/3 → 0, where the first map is x ↦ 3x and the second is the reduction mod 3. The
orders are 4, 12 and 3, and 12 = 4 · 3. (b) The sequences 0 → Z/2 → Z/4 → Z/2 → 0 and 0 → Z/2 → Z/2 ⊕ Z/2 → Z/2 → 0
have the same orders 2, 4 and 2, but Z/4 has an element of order 4 and Z/2 ⊕ Z/2 has none. The program checks
exactness at each place by listing kernels and images, and finds the orders of the elements.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram


def group(mods):
    return list(product(*(range(m) for m in mods)))


def hom(mods_src, mods_dst, mat):
    """The map x ↦ M x, reduced mod the target; it checks that M is well defined."""
    for j, n in enumerate(mods_src):
        assert all(n * mat[i][j] % m == 0 for i, m in enumerate(mods_dst))
    return lambda x: tuple(sum(mat[i][j] * x[j] for j in range(len(x))) % m for i, m in enumerate(mods_dst))


def exact_ses(A, B, C, i, p):
    """0 → A → B → C → 0 is exact: i is one to one, im i = ker p, and p is onto."""
    zero = tuple(0 for _ in C[0])
    return (len({i(a) for a in A}) == len(A) and {i(a) for a in A} == {b for b in B if p(b) == zero}
            and {p(b) for b in B} == set(C))


def order(x, mods):
    k = 1
    while any(k * a % m for a, m in zip(x, mods)):
        k += 1
    return k


Z4, Z12, Z3 = group([4]), group([12]), group([3])
assert exact_ses(Z4, Z12, Z3, hom([4], [12], [[3]]), hom([12], [3], [[1]]))
assert (len(Z4), len(Z12), len(Z3)) == (4, 12, 3) and 12 == 4 * 3
Z2, V = group([2]), group([2, 2])
assert exact_ses(Z2, Z4, Z2, hom([2], [4], [[2]]), hom([4], [2], [[1]]))
assert exact_ses(Z2, V, Z2, hom([2], [2, 2], [[1], [0]]), hom([2, 2], [2], [[0, 1]]))
assert (len(Z2), len(Z4), len(V)) == (2, 4, 4)
assert max(order(x, [4]) for x in Z4) == 4 and max(order(x, [2, 2]) for x in V) == 2

ALT = ("Left: the row 0, Z/4, Z/12, Z/3, 0 with the arrows 3 and reduction, and the orders 4, 12 and 3 below the groups. "
       "Right: two rows, 0, Z/2, Z/4, Z/2, 0 and 0, Z/2, Z/2 plus Z/2, Z/2, 0, with the orders 2, 4 and 2 below.")


def row(d, y, objs, names, tag):
    xs = (0.0, 1.0, 2.35, 3.7, 4.7)
    for k, (x, t) in enumerate(zip(xs, objs)):
        d.obj(f"{tag}{k}", (x, y), t)
    for k, n in enumerate(names):
        d.arr(f"{tag}{k}", f"{tag}{k + 1}", n)


def orders(c, y, nums):
    for x, n in zip((1.0, 2.35, 3.7), nums):
        c.label((x, y), n, size="scriptsize", color="muted", pos="center")


@figure("f6-abc-exact", size=(FULL, 1.7), panels=2, alt=ALT)
def exact(a, b):
    d = Diagram(a, size="small", label_size="scriptsize")
    row(d, 0.6, ("0", r"\mathbb{Z}/4", r"\mathbb{Z}/12", r"\mathbb{Z}/3", "0"), ("", "3", r"\mathrm{mod}\ 3", ""), "a")
    orders(a, 0.15, ("4", "12", "3"))
    a.label((2.35, -0.35), r"12 = 4 \cdot 3", size="scriptsize", pos="center")
    a.caption = "orders multiply"
    e = Diagram(b, size="small", label_size="scriptsize")
    row(e, 1.0, ("0", r"\mathbb{Z}/2", r"\mathbb{Z}/4", r"\mathbb{Z}/2", "0"), ("", "2", r"\mathrm{mod}\ 2", ""), "b")
    orders(b, 0.6, ("2", "4", "2"))
    row(e, 0.0, ("0", r"\mathbb{Z}/2", r"\mathbb{Z}/2 \oplus \mathbb{Z}/2", r"\mathbb{Z}/2", "0"), ("", "", "", ""), "c")
    orders(b, -0.4, ("2", "4", "2"))
    b.caption = "same orders, different middle groups"
