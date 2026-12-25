"""F14, Chapter 1, fig:mnct-brackets. The two ways to bracket a product of three factors, as trees.

(a) The tree of ((x, y), z): x and y meet first. (b) The tree of (x, (y, z)): y and z meet first. An arrow between
the two elements shows the associator. The program builds both elements as nested pairs, checks that they are
different, and checks that the map ((x, y), z) → (x, (y, z)) is a bijection on small sets.
"""

from itertools import product

from mhb.figlib import FULL, figure

X, Y, Z = range(2), range(3), range(2)
left = [((x, y), z) for (x, y), z in product(product(X, Y), Z)]
right = [(x, (y, z)) for x, (y, z) in product(X, product(Y, Z))]


def alpha(t):
    (x, y), z = t
    return (x, (y, z))


assert sorted(map(alpha, left)) == sorted(right) and len(set(left)) == len(left) == 12
assert (("x", "y"), "z") != ("x", ("y", "z"))


def leaves(t):
    """The letters of a nested pair from left to right."""
    return [t] if isinstance(t, str) else leaves(t[0]) + leaves(t[1])


def tex(t):
    return t if isinstance(t, str) else f"({tex(t[0])}, {tex(t[1])})"


ALT = ("Two trees with the leaves x, y, z on top, and an arrow with the name alpha from the left tree to the right one. "
       "Left: x and y join at the pair (x, y), which then joins z at the root ((x, y), z). Right: y and z join at the "
       "pair (y, z), which then joins x at the root (x, (y, z)).")


def tree(c, t, x0):
    """Draw the tree of the nested pair t with its leaves at height 2 and its root at height 0."""
    at = {name: (x0 + 1.0 * i, 2.0) for i, name in enumerate(leaves(t))}

    def node(s):
        if isinstance(s, str):
            c.label(at[s], s, pos="above", size="small")
            return at[s]
        p, q = node(s[0]), node(s[1])
        n = len(leaves(s))
        # the two edges of a node go down with slope 1 from its leftmost and rightmost leaf
        lo, hi = at[leaves(s)[0]][0], at[leaves(s)[-1]][0]
        v = ((lo + hi) / 2, 2.0 - (hi - lo) / 2)
        for u in (p, q):
            c.segment(u, v, color="accent" if n == 2 else "ink", width=1.2)
        c.point(v, color="accent" if n == 2 else "ink", r=2.0)
        if n == 2:
            first = s[0] == leaves(t)[0]
            c.label(v, tex(s), pos="left" if first else "right", color="accent", size="footnotesize")
        return v

    root = node(t)
    c.label((root[0], root[1] - 0.12), tex(t), pos="below", size="small")
    return root


@figure("f14-mnct-brackets", size=(FULL, 1.75), alt=ALT)
def brackets(a):
    s, t = (("x", "y"), "z"), ("x", ("y", "z"))
    assert alpha(s) == t
    p = tree(a, s, 0.0)
    q = tree(a, t, 4.0)
    y = p[1] - 0.27
    a.arrow((p[0] + 0.85, y), (q[0] - 0.85, y))
    a.label(((p[0] + q[0]) / 2, y), r"\alpha", pos="above", size="small")
