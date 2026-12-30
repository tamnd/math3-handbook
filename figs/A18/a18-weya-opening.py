"""A18, Chapter 1, fig:weya-opening. The rewriting of the word d d x x (that is, d^2 x^2, with d for the derivative
del) into normal order, as a binary tree. Each internal node is a word; the pair d x that the step replaces is
underlined, the left child puts x d in its place and the right child deletes it (the term 1). The rule always takes
the leftmost pair d x. Checked: every leaf is in normal order, the leaves collect into x^2 d^2 + 4 x d + 2, the tree
has 6 steps and 7 leaves, the same normal form comes from the formula d^b x^c = sum_j j! C(b, j) C(c, j) x^(c-j)
d^(b-j), and both sides act on x^2, x^3 and x^5 in the same way (on x^2 both give 12 x^2)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from collections import Counter  # noqa: E402
from math import comb, factorial  # noqa: E402


def tree(w):
    """The rewriting tree of w: (word, index of the leftmost pair dx, left subtree, right subtree), or (word,) for a
    word in normal order."""
    i = w.find("dx")
    if i < 0:
        return (w,)
    return (w, i, tree(w[:i] + "xd" + w[i + 2:]), tree(w[:i] + w[i + 2:]))


def leaves(t):
    return [t[0]] if len(t) == 1 else leaves(t[2]) + leaves(t[3])


def steps(t):
    return 0 if len(t) == 1 else 1 + steps(t[2]) + steps(t[3])


def depth(t):
    return 0 if len(t) == 1 else 1 + max(depth(t[2]), depth(t[3]))


ROOT = "ddxx"
T = tree(ROOT)
LEAVES = leaves(T)
assert all("dx" not in w for w in LEAVES)
NORMAL = Counter((w.count("x"), w.count("d")) for w in LEAVES)        # (a, b) stands for x^a d^b
assert NORMAL == {(2, 2): 1, (1, 1): 4, (0, 0): 2}
assert steps(T) == 6 and len(LEAVES) == 7 and depth(T) == 4
assert LEAVES == ["xxdd", "xd", "xd", "xd", "", "xd", ""]

# the formula d^b x^c = sum_j j! C(b, j) C(c, j) x^(c-j) d^(b-j), for b = c = 2
assert {(2 - j, 2 - j): factorial(j) * comb(2, j) ** 2 for j in range(3)} == dict(NORMAL)


def act(word, m):
    """The word, read right to left as operators, applied to x^m: a pair (coefficient, exponent)."""
    c = 1
    for ch in reversed(word):
        if ch == "x":
            m += 1
        else:
            c, m = c * m, m - 1
            if c == 0:
                return 0, 0
    return c, m


for m in (2, 3, 5):
    rhs = sum(n * act("x" * a + "d" * b, m)[0] for (a, b), n in NORMAL.items())
    assert act(ROOT, m) == (rhs, m)
assert act(ROOT, 2) == (12, 2)

ALT = ("A tree that grows downward from the word del squared x squared at the top. In each word one pair del x is "
       "underlined. Each word has two children: the left child replaces the pair by x del, and the right child "
       "deletes the pair. After six steps the seven leaves on the bottom row are x squared del squared, x del, x del, "
       "x del, 1, x del and 1. A brace under the leaves collects them into x squared del squared plus 4 x del plus 2.")


def power(s, e):
    return "" if e == 0 else s if e == 1 else f"{s}^{e}"


def tex(w, i=None):
    """The TeX of a word, with the pair at index i underlined. A leaf (i None) is written with powers."""
    if i is None:
        a, b = w.count("x"), w.count("d")
        return power("x", a) + power(r"\partial", b) if a + b else "1"
    if w == ROOT:
        return r"\partial\underline{\partial x}x"
    sym = {"x": "x", "d": r"\partial "}
    head = "".join(sym[ch] for ch in w[:i])
    tail = "".join(sym[ch] for ch in w[i + 2:])
    return (head + r"\underline{\partial x}" + tail).strip()


DY = 0.72        # the drop from one level to the next
H = 0.19         # the half height of a word: edges stop short of it
BOTTOM = -depth(T) * DY


def place(t, level, xs, nodes, edges):
    """Leaves in a row at the bottom, each internal node above the middle of its two children. Returns the point."""
    if len(t) == 1:
        p = (xs.pop(0), BOTTOM)
        nodes.append((p, tex(t[0])))
        return p
    a = place(t[2], level + 1, xs, nodes, edges)
    b = place(t[3], level + 1, xs, nodes, edges)
    p = ((a[0] + b[0]) / 2, -level * DY)
    nodes.append((p, tex(t[0], t[1])))
    edges += [(p, a), (p, b)]
    return p


@figure("a18-weya-opening", size=(4.25, 2.6), aspect="equal", alt=ALT)
def draw(c):
    nodes, edges = [], []
    place(T, 0, list(range(len(LEAVES))), nodes, edges)
    for p, text in nodes:
        c.label(p, text, pos="center")
    for (x0, y0), (x1, y1) in edges:
        c.segment((x0, y0 - H), (x1, y1 + H), color="ink", width=style.VECTOR)
    n = len(LEAVES) - 1
    c.brace((n + 0.3, BOTTOM - 0.27), (-0.3, BOTTOM - 0.27))
    c.label((n / 2, BOTTOM - 0.55), r"x^2\partial^2 + 4x\partial + 2", pos="below", color="accent")
