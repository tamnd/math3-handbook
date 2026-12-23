r"""G17, Chapter 6, fig:bsth-amalgam.

The tree of Z/4 *_{Z/2} Z/6 = SL(2, Z), computed with the matrices S and U: a vertex gA or gB is the set of the matrices
gS^i or gU^i. The square A is in the middle.
"""

import math

from mhb.figlib import figure

S = (0, -1, 1, 0)
U = (0, -1, 1, 1)


def mul(m, n):
    return (m[0] * n[0] + m[1] * n[2], m[0] * n[1] + m[1] * n[3], m[2] * n[0] + m[3] * n[2], m[2] * n[1] + m[3] * n[3])


def value(word):
    m = (1, 0, 0, 1)
    for c in word:
        m = mul(m, S if c == "s" else U)
    return m


def coset(word, gen):
    out, m = [], value(word)
    for _ in range(12):
        m = mul(m, gen)
        out.append(m)
    return frozenset(out)


squares, dots, edges = {}, {}, []   # word of the coset -> its place


def far_out(word):
    """The number of letters of the word, without a letter s at the start."""
    return len(word.replace("uu", "u")) - (word[:1] == "s")


def grow(word, p, angle, step, depth):
    """word names a coset of B at the place p; angle is the direction in which we came."""
    dots[word] = p
    for k, turn in ((1, 48), (2, -48)):
        t = math.radians(angle + (turn if depth else turn))
        half = (p[0] + step * math.cos(t), p[1] + step * math.sin(t))
        far = (p[0] + 2 * step * math.cos(t), p[1] + 2 * step * math.sin(t))
        w = word + "u" * k
        squares[w] = half
        edges.append((word, w, w))
        if depth < 3:
            edges.append((w + "s", w, w + "s"))
            grow(w + "s", far, angle + turn * 0.62, step * 0.66, depth + 1)


squares[""] = (0.0, 0.0)
edges += [("", "", ""), ("s", "", "s")]
grow("", (0.95, 0.0), 0, 0.62, 0)
grow("s", (-0.95, 0.0), 180, 0.62, 0)

# different names are different vertices, each edge gC lies in the cosets of its ends, and the valences are 2 and 3
A = {w: coset(w, S) for w in squares}
B = {w: coset(w, U) for w in dots}
assert len(set(A.values())) == len(A) and len(set(B.values())) == len(B)
assert all(value(g) in A[sq] and value(g) in B[dot] for dot, sq, g in edges)
assert all(sum(e[0] == w for e in edges) == 3 for w in dots)
assert len(edges) == len(A) + len(B) - 1


def tex(w):
    return w.replace("uu", "u^2") or "1"


ALT = ("A tree in which squares and dots alternate. A square has two edges and a dot has three. The square 1 is in the middle, "
       "and the thick edge joins it to the dot 1 on its right. The dot s is on its left. Beyond the dot 1 are the squares u "
       "and u squared and the dots us and u squared s.")


@figure("g17-bsth-amalgam", size=(5.08, 2.9), alt=ALT)
def amalgam(c):
    for dot, sq, g in edges:
        thick = g == ""
        c.path([dots[dot], squares[sq]], color="accent" if thick else "ink", width=2.6 if thick else 0.8)
    h = 0.055
    for w, (x, y) in squares.items():
        k = h if far_out(w) < 3 else 0.6 * h
        c.path([(x - k, y - k), (x + k, y - k), (x + k, y + k), (x - k, y + k)], closed=True, fill="ink", width=0.4)
    for w, p in dots.items():
        c.point(p, color="ink", r=2.2 if far_out(w) < 3 else 1.4)
    c.label((0, 0), "1", pos="above", gap=6)
    c.label(dots[""], "1", pos="right", gap=6)
    c.label(dots["s"], "s", pos="left", gap=6)
    c.label((0.5, 0), "C", pos="below", color="accent", gap=5)
    for w, p in list(squares.items()) + list(dots.items()):
        if 1 <= far_out(w) <= 2:
            right = w[0] == "u"
            up = p[1] > 0
            c.label(p, tex(w), pos=("above " if up else "below ") + ("left" if right else "right"), gap=4)
