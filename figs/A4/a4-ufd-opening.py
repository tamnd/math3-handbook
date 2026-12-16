"""A4, Chapter 4, fig:ufd-opening. The two factor trees of 6 in Z[sqrt(-5)].

Left tree: 6 = 2 * 3. Right tree: 6 = (1 + sqrt(-5))(1 - sqrt(-5)). Under each leaf is its norm a^2 + 5 b^2. The
program checks both products with integer pairs (a, b) for a + b sqrt(-5), checks the norms 4, 9, 6, 6, and checks
that no element has norm 2 or 3, so that no leaf splits.
"""

from mhb.figlib import FULL, figure, style


def mul(u, v):
    """The product of a + b sqrt(-5) and c + d sqrt(-5)."""
    return (u[0] * v[0] - 5 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def norm(u):
    return u[0] ** 2 + 5 * u[1] ** 2


LEAVES = [(2, 0), (3, 0), (1, 1), (1, -1)]
assert mul(LEAVES[0], LEAVES[1]) == (6, 0) and mul(LEAVES[2], LEAVES[3]) == (6, 0)
assert [norm(u) for u in LEAVES] == [4, 9, 6, 6]
assert not any(norm((a, b)) in (2, 3) for a in range(-3, 4) for b in range(-2, 3))

ALT = ("Two factor trees side by side. Left: 6 at the top, with branches down to 2 and 3. Right: 6 at the top, with "
       "branches down to 1 plus root minus 5 and 1 minus root minus 5. Under the leaves are their norms: N = 4, "
       "N = 9, N = 6 and N = 6.")


@figure("a4-ufd-opening", size=(FULL, 1.6), alt=ALT)
def opening(c):
    def tree(x0, left, right, n1, n2):
        top, low = (x0, 1.6), (0.0, 0.0)
        c.label(top, "6", pos="center")
        for dx, name, n in ((-1.0, left, n1), (1.0, right, n2)):
            leaf = (x0 + dx, 0.0)
            c.segment((x0 + 0.12 * dx, 1.42), (x0 + 0.82 * dx, 0.22), color="muted", width=style.CTRL)
            c.label(leaf, name, pos="center")
            c.label((leaf[0], -0.55), rf"N = {n}", pos="center", size="footnotesize", color="accent")
        del low

    tree(0.0, "2", "3", 4, 9)
    tree(4.6, r"1 + \sqrt{-5}", r"1 - \sqrt{-5}", 6, 6)
    c.text((2.3, 0.8), "or", pos="center")
