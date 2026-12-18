"""F6, Chapter 3, fig:eqv-opening. Matrices and spaces of finite dimension.

On the left, the category Mat_K with one object n for each dimension. On the right, some objects of FinVect_K,
grouped in classes of isomorphic spaces: the zero space; K and a line in K^2; K^2, the polynomials of degree less
than 2 and the functions on a set with two elements. The dashed arrows send n to K^n. Over the field with two
elements, the program counts the m × n matrices, 2^(mn), and the linear maps K^n → K^m, by testing every function
K^n → K^m for linearity, and checks that the two numbers agree for m, n ≤ 2.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram


def vectors(n):
    return list(product((0, 1), repeat=n))


def add(u, v):
    return tuple((a + b) % 2 for a, b in zip(u, v))


def linear_maps(n, m):
    """The number of functions F_2^n → F_2^m that keep sums (over F_2 this is linearity)."""
    dom, cod = vectors(n), vectors(m)
    count = 0
    for values in product(cod, repeat=len(dom)):
        f = dict(zip(dom, values))
        if all(f[add(u, v)] == add(f[u], f[v]) for u in dom for v in dom):
            count += 1
    return count


for n in range(3):
    for m in range(3):
        assert linear_maps(n, m) == 2 ** (m * n)

ALT = ("On the left, a column of the objects 0, 1, 2 of Mat K. On the right, three boxes of spaces: the zero space; "
       "K and a line in K squared; K squared, the polynomials of degree less than 2 and the functions on a set with "
       "two elements. Dashed arrows go from each n to K to the n in its box.")


@figure("f6-eqv-opening", size=(FULL, 1.9), alt=ALT)
def opening(c):
    d = Diagram(c)
    rows = {0: 0.0, 1: 1.0, 2: 2.0}
    for n, y in rows.items():
        d.obj(f"n{n}", (0.0, y), str(n))
    d.arr("n0", "n1", "", color="muted")
    d.arr("n1", "n2", "", color="muted")
    boxes = {0: [("K0", "\\{0\\}")],
             1: [("K1", "K"), ("line", "\\{(x, x)\\}")],
             2: [("K2", "K^2"), ("poly", "K[t]_{<2}"), ("fun", "K^{\\{a, b\\}}")]}
    for n, items in boxes.items():
        y = rows[n]
        c.rounded_rect(1.7, y - 0.3, 1.7 + 1.25 * len(items), y + 0.3, 0.12, color="muted")
        for i, (key, tex) in enumerate(items):
            d.obj(key, (2.3 + 1.25 * i, y), tex)
    for n, key in ((0, "K0"), (1, "K1"), (2, "K2")):
        d.arr(f"n{n}", key, "", dash="dashed", color="accent")
    c.text((0.0, 2.6), r"$\mathrm{Mat}_K$")
    c.text((3.0, 2.6), r"$\mathsf{FinVect}_K$")
