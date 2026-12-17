"""A6, Chapter 3, fig:proj-koszul. The Koszul complex of k[x, y] as a diagram of monomials.

The complex 0 -> R -> R^2 -> R -> k -> 0 over R = k[x, y], with d2 = (-y, x)^T: e12 -> -y e1 + x e2 and
d1 = (x y): e1 -> x, e2 -> y. Left: the monomials x^i y^j of R. The image of R e1 is x R and the image of R e2 is
y R; they cover every monomial except 1, which is the cokernel k. The two images overlap in x y R, and the kernel of
d1 is isomorphic to that overlap by (a, b) -> x a: a monomial x y m is hit twice, once as x (y m) and once as
y (x m), and (-y m, x m) = m d2(e12) is what d1 sends to 0. The program checks d1 d2 = 0 on polynomials, that
the image of d1 is spanned by the monomials other than 1, and exactness degree by degree: in degree n >= 1 the rank
of d1 on (R^2)_n = R_{n-1}^2 is n + 1 and its kernel has dimension n - 1 = dim R_{n-2}, the dimension of the image
of the injective map d2.
"""

import numpy as np

from mhb.figlib import FULL, figure


def mul(p, q):
    """The product of two polynomials stored as {(i, j): coefficient} for x^i y^j."""
    out = {}
    for (a, b), u in p.items():
        for (c, d), v in q.items():
            out[(a + c, b + d)] = out.get((a + c, b + d), 0) + u * v
    return {m: c for m, c in out.items() if c}


def add(p, q):
    out = dict(p)
    for m, c in q.items():
        out[m] = out.get(m, 0) + c
    return {m: c for m, c in out.items() if c}


X, Y = {(1, 0): 1}, {(0, 1): 1}
D2 = ({(0, 1): -1}, {(1, 0): 1})                  # e12 -> (-y, x)
assert add(mul(X, D2[0]), mul(Y, D2[1])) == {}    # d1 d2 (e12) = -x y + y x = 0


def mons(n):
    return [(i, n - i) for i in range(n + 1)]


for n in range(1, 8):
    src = [("e1", m) for m in mons(n - 1)] + [("e2", m) for m in mons(n - 1)]
    tgt = mons(n)
    M = np.zeros((len(tgt), len(src)), dtype=int)
    for k, (e, (i, j)) in enumerate(src):
        M[tgt.index((i + 1, j) if e == "e1" else (i, j + 1)), k] = 1
    r = np.linalg.matrix_rank(M)
    assert r == n + 1                                    # d1 is onto R_n for n >= 1: only 1 is missed
    assert len(src) - r == n - 1 == len(mons(n - 2))    # ker d1 in degree n has the dimension of R_{n-2}

ALT = ("Left: a 4 by 4 grid of the monomials x to the i times y to the j, with 1 at the lower left, powers of x to "
       "the right and powers of y upward. The cell of 1 is tinted in one colour, the rest of the bottom row (x, x "
       "squared, x cubed) in a second, the rest of the left column (y, y squared, y cubed) in a third, and the "
       "block of monomials divisible by x y in a fourth. Right: the complex 0, R, R squared, R, k, 0 with the maps "
       "(-y, x) transposed, (x y) and the quotient map, and under it the rules e12 goes to -y e1 + x e2, e1 goes "
       "to x and e2 goes to y. A legend matches the colours: the monomial 1, which is the cokernel k; x R but "
       "not y R; y R but not x R; and the overlap x y R, which is isomorphic to the kernel of (x y).")

COL = {"one": "series4", "x": "series1", "y": "series2", "xy": "series3"}


def name(i, j):
    def part(v, e):
        return "" if e == 0 else v if e == 1 else f"{v}^{e}"
    return part("x", i) + part("y", j) or "1"


def rect(c, x0, y0, x1, y1, color):
    g = 0.06
    c.region([(x0 + g, y0 + g), (x1 - g, y0 + g), (x1 - g, y1 - g), (x0 + g, y1 - g)], color=color, k=0.8)


@figure("a6-proj-koszul", size=(FULL, 2.3), alt=ALT)
def koszul(c):
    s = 0.95
    rect(c, -0.5 * s, -0.5 * s, 0.5 * s, 0.5 * s, COL["one"])
    rect(c, 0.5 * s, -0.5 * s, 3.5 * s, 0.5 * s, COL["x"])
    rect(c, -0.5 * s, 0.5 * s, 0.5 * s, 3.5 * s, COL["y"])
    rect(c, 0.5 * s, 0.5 * s, 3.5 * s, 3.5 * s, COL["xy"])
    for i in range(4):
        for j in range(4):
            c.label((i * s, j * s), name(i, j), pos="center", size="footnotesize")
    x0, y0 = 4.6, 3.0
    xs = [x0 + k for k in (0.0, 1.0, 2.6, 4.2, 5.4, 6.4)]
    for x, t in zip(xs, ("0", "R", "R^2", "R", "k", "0")):
        c.label((x, y0), t, pos="center")
    labels = (None, r"\left(\begin{smallmatrix} -y \\ x \end{smallmatrix}\right)", r"(x\ y)", None, None)
    for a, b, lab in zip(xs, xs[1:], labels):
        c.arrow((a + 0.25, y0), (b - 0.3, y0), width=0.7)
        if lab:
            c.label(((a + b) / 2, y0 + 0.12), lab, pos="above", size="footnotesize", box=(0.9, 0.55))
    c.label((xs[1], y0 - 0.6), r"e_{12} \mapsto -y\,e_1 + x\,e_2", pos="right", size="footnotesize")
    c.label((xs[2] + 0.6, y0 - 1.1), r"e_1 \mapsto x,\ \ e_2 \mapsto y", pos="right", size="footnotesize")
    rows = (("one", r"1 \text{, the cokernel } k"), ("x", r"x\,R \text{, not in } y\,R"),
            ("y", r"y\,R \text{, not in } x\,R"), ("xy", r"x R \cap y R = x y\,R \cong \ker\,(x\ y)"))
    for n, (key, words) in enumerate(rows):
        y = 1.3 - 0.5 * n
        rect(c, x0 - 0.05, y - 0.2, x0 + 0.45, y + 0.2, COL[key])
        c.label((x0 + 0.6, y), words, pos="right", size="footnotesize")
