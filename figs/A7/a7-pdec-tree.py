"""A7, Chapter 4, fig:pdec-tree. The splitting tree of (xy, xz, yz) in k[x, y, z].

A monomial is a tuple of exponents. A node J with a generator uv, where u and v share no variable, has the children
(J, u) and (J, v), each cut down to its minimal generators. The program builds the tree by always splitting the
first generator that is not a variable, and checks that the leaves are (x, y), (x, z), (x, y) and (y, z), and that
a monomial of degree at most 3 lies in (xy, xz, yz) exactly when it lies in every leaf.
"""

import itertools

from mhb.figlib import WIDE, figure, tint

VARS = "xyz"


def minimal(gens):
    gens = set(gens)
    return tuple(sorted(g for g in gens if not any(h != g and all(a >= b for a, b in zip(g, h)) for h in gens)))


def name(gens):
    def mono(g):
        return "".join(v if e == 1 else f"{v}^{e}" for v, e in zip(VARS, g) if e)
    return "(" + ", ".join(mono(g) for g in sorted(gens, key=lambda g: (sum(g), [-e for e in g]))) + ")"


def split(gens):
    """The tree as (ideal, children)."""
    for g in sorted(gens, reverse=True):
        if sum(g) > 1:
            i = next(k for k, e in enumerate(g) if e)
            u = tuple(1 if k == i else 0 for k in range(3))
            v = tuple(e - u[k] for k, e in enumerate(g))
            return (gens, [split(minimal(gens + (u,))), split(minimal(gens + (v,)))])
    return (gens, [])


ROOT = minimal([(1, 1, 0), (1, 0, 1), (0, 1, 1)])
TREE = split(ROOT)


def leaves(t):
    return [t[0]] if not t[1] else [l for ch in t[1] for l in leaves(ch)]


LEAVES = leaves(TREE)
assert [name(l) for l in LEAVES] == ["(x, y)", "(x, z)", "(x, y)", "(y, z)"]
assert [name(ch[0]) for ch in TREE[1]] == ["(x, yz)", "(y, xz)"]
member = lambda gens, m: any(all(a >= b for a, b in zip(m, g)) for g in gens)
for m in itertools.product(range(4), repeat=3):
    if sum(m) <= 3:
        assert member(ROOT, m) == all(member(l, m) for l in LEAVES)

ALT = ("A tree with three levels. The root (xy, xz, yz) has two children, (x, yz) and (y, xz). The child (x, yz) has "
       "the leaves (x, y) and (x, z). The child (y, xz) has the leaves (x, y) and (y, z). The two copies of the leaf "
       "(x, y) are shaded.")

COL = "accent"
W, H = 0.95, 0.75


def draw(c, t, x, y, dx):
    label = name(t[0])
    if not t[1] and label == "(x, y)":
        c.rounded_rect(x - 0.3, y - 0.14, x + 0.3, y + 0.14, 0.06, color=tint(COL, 0.5), width=0.5,
                       fill=tint(COL, 0.8))
    c.label((x, y), label, pos="center", size="footnotesize")
    for k, ch in enumerate(t[1]):
        cx = x + (k - 0.5) * dx
        c.segment((x + (k - 0.5) * 0.4, y - 0.16), (cx, y - H + 0.16), color="muted", width=0.5)
        draw(c, ch, cx, y - H, dx / 2)


@figure("a7-pdec-tree", size=(WIDE * 0.85, 1.9), alt=ALT)
def tree(c):
    draw(c, TREE, 0, 0, 4 * W / 2 * 1.1)
