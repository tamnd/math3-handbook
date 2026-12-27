"""C9, Chapter 11, fig:pqcs-splitting. The tree of factors of X^256 + 1 modulo 3329.

The node at depth l and place b is X^(256 / 2^l) - 17^(128 (2 BitRev_l(b) + 1) / 2^l), and the two children of a
node are X^m - s and X^m + s for one s. The program checks for the
top levels that each node is the product of its two children, and for the 128 leaves X^2 - 17^(2 BitRev7(i) + 1)
that their product is X^256 + 1 modulo 3329 and that no leaf has a root, since each constant is not a square
modulo 3329. It asserts 128 distinct leaves.
"""

from mhb.figlib import figure, style

Q = 3329


def br(x, bits):
    return int(format(x, f"0{bits}b")[::-1], 2) if bits else 0


def node(level, b):
    return 256 >> level, pow(17, (128 * (2 * br(b, level) + 1)) >> level, Q)


def mul(p, r):
    out = [0] * (len(p) + len(r) - 1)
    for i, u in enumerate(p):
        for j, v in enumerate(r):
            out[i + j] = (out[i + j] + u * v) % Q
    return out


def poly(deg, c):
    return [(-c) % Q] + [0] * (deg - 1) + [1]


for level in range(3):
    for b in range(2 ** level):
        assert mul(poly(*node(level + 1, 2 * b)), poly(*node(level + 1, 2 * b + 1))) == poly(*node(level, b))
LEAVES = [node(7, i)[1] for i in range(128)]
P = [1]
for g in LEAVES:
    P = mul(P, poly(2, g))
assert P == poly(256, Q - 1) and len(set(LEAVES)) == 128
assert all(pow(g, (Q - 1) // 2, Q) == Q - 1 for g in LEAVES)
assert node(1, 0)[1] == 1729 and node(2, 0)[1] == 2580 and node(2, 2)[1] == 3289 and LEAVES[:2] == [17, Q - 17]
assert all(node(level, 2 * b + 1)[1] == Q - node(level, 2 * b)[1] for level in range(1, 8) for b in range(2 ** (level - 1)))
assert LEAVES[126:] == [pow(17, 127, Q), Q - pow(17, 127, Q)]

ALT = ("A binary tree. The root is X to the 256 plus 1. Its children are X to the 128 minus 1729 and X to the 128 "
       "plus 1729. Their children are X to the 64 minus and plus 2580, and X to the 64 minus and plus 3289. Dots "
       "stand for four more levels. The bottom row shows X squared minus and plus 17, dots, and X squared minus and plus 17 to the 127, "
       "with a brace: 128 factors of degree 2, none of which splits. On the left the degrees 256, 128, 64 and 2.")


def text(level, b):
    if level == 0:
        return "X^{256} + 1"
    deg, c = node(level, b - b % 2)
    return f"X^{{{deg}}} {'-' if b % 2 == 0 else '+'} {c}"


@figure("c9-pqcs-splitting", size=(5.2, 2.5), aspect="auto", alt=ALT)
def splitting(c):
    c.view(-1.5, 16.5, -0.9, 6.6)
    ys = {0: 6, 1: 4.6, 2: 3.2}
    xs = {0: [8], 1: [4, 12], 2: [2, 6, 10, 14]}
    for level in (1, 2):
        for b, x in enumerate(xs[level]):
            px = xs[level - 1][b // 2]
            c.segment((px, ys[level - 1] - 0.25), (x, ys[level] + 0.3), width=style.CTRL)
    for level in (0, 1, 2):
        for b, x in enumerate(xs[level]):
            c.label((x, ys[level]), text(level, b), pos="center", size="footnotesize")
        c.label((-1.2, ys[level]), str(256 >> level), pos="center", size="scriptsize", color="muted")
    for x in xs[2]:
        c.segment((x, ys[2] - 0.3), (x, 2.0), width=style.CTRL, dash="dotted")
    c.label((-1.2, 0.9), "2", pos="center", size="scriptsize", color="muted")
    leaves = [(1.2, "X^2 - 17"), (4.0, "X^2 + 17"), (12.0, "X^2 - 17^{127}"), (14.8, "X^2 + 17^{127}")]
    for x, t in leaves:
        c.label((x, 0.9), t, pos="center", size="footnotesize")
    c.label((8, 0.9), r"\cdots", pos="center")
    c.brace((15.6, 0.2), (0.4, 0.2), "128 factors of degree 2, none splits", math=False, size="footnotesize")
