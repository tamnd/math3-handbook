"""D12, Chapter 4, fig:dst-binomial-heap. The union of a binomial heap of 7 keys and one of 6 keys.

A binomial heap of n keys has one binomial tree B_k for each bit 1 of n in base 2. Above are the heap of the keys
12, 7, 25, 15, 28, 33, 41 (7 = 111 in base 2: trees B_0, B_1, B_2) and the heap of 18, 3, 37, 10, 8, 29 (6 = 110: B_1
and B_2), each built by insertions. Below is their union, a heap of 13 = 1101 keys: B_0, B_2 and B_3. The method: the
program builds the heaps with the union of prop:dst-binomial-union (insertion is the union with a heap of one key),
links two trees of the same order by making the larger root a child of the smaller root, and checks the heap order,
the shape of each B_k (2^k nodes, root degree k) and the orders 0, 2, 3 of the union.
"""

from mhb.figlib import FULL, figure, style, tint


def link(s, t):
    """Link two trees (key, children) of the same order; children are kept with the largest order first."""
    if t[0] < s[0]:
        s, t = t, s
    return (s[0], [t] + s[1])


def order(t):
    return len(t[1])


def size(t):
    return 1 + sum(size(u) for u in t[1])


def union(h1, h2):
    """Heaps are lists of trees in increasing order, at most one of each order: binary addition with carries."""
    a = {order(t): t for t in h1}
    b = {order(t): t for t in h2}
    out, carry, k = [], None, 0
    while k <= max(list(a) + list(b) + [-1]) or carry:
        ts = [t for t in (a.get(k), b.get(k), carry) if t]
        carry = None
        if len(ts) == 1:
            out.append(ts[0])
        elif len(ts) == 2:
            carry = link(ts[0], ts[1])
        elif len(ts) == 3:
            out.append(ts[2])
            carry = link(ts[0], ts[1])
        k += 1
    return out


def build(keys):
    h = []
    for x in keys:
        h = union(h, [(x, [])])
    return h


def heap_ok(t):
    return all(u[0] > t[0] and heap_ok(u) for u in t[1])


def shape_ok(t):
    k = order(t)
    return size(t) == 2 ** k and [order(u) for u in t[1]] == list(range(k - 1, -1, -1)) and all(
        shape_ok(u) for u in t[1])


H1 = build([12, 7, 25, 15, 28, 33, 41])
H2 = build([18, 3, 37, 10, 8, 29])
U = union(H1, H2)
assert [order(t) for t in H1] == [0, 1, 2] and [order(t) for t in H2] == [1, 2]
assert [order(t) for t in U] == [0, 2, 3]
assert all(heap_ok(t) and shape_ok(t) for t in H1 + H2 + U)
assert sorted(t[0] for t in U)[0] == 3

ALT = ("Top left, a binomial heap H1 of 7 keys: a tree B2 with root 7, a tree B1 with root 28 and child 33, and a "
       "single node 41. Top right, a heap H2 of 6 keys: a tree B2 with root 3 and a tree B1 with root 8 and child "
       "29. Below, their union of 13 keys: a tree B3 of eight nodes with the smallest key 3 at its root, a tree B2 "
       "with root 8, and a single node 41. The roots are shaded.")

DX, DY, R = 0.42, 0.45, 0.15


def layout(t, x, y, pts, edges):
    """Place t with its leftmost leaf at x and its root at height y; the children go below, from left to right,
    the largest order first, and the root sits above the middle of its children. Returns the next free x and the
    position of the root."""
    if not t[1]:
        pts.append(((x, y), t[0]))
        return x + DX, (x, y)
    roots = []
    for u in t[1]:
        x, r = layout(u, x, y - DY, pts, edges)
        roots.append(r)
    p = ((roots[0][0] + roots[-1][0]) / 2, y)
    pts.append((p, t[0]))
    edges += [(p, r) for r in roots]
    return x, p


def draw_heap(c, heap, x, y, name):
    pts, edges = [], []
    x0 = x
    for t in reversed(heap):
        x = layout(t, x, y, pts, edges)[0] + 0.25
    for p, q in edges:
        c.segment(p, q, color="muted", width=style.CTRL)
    for p, k in pts:
        c.circle(p, R, color="ink", width=style.CTRL, fill=tint("accent", 0.85) if p[1] == y else "white")
        c.label(p, str(k), pos="center", size="scriptsize")
    c.label((x0 - R - 0.1, y), name, pos="left", size="footnotesize")
    return x


@figure("d12-dst-binomial-heap", size=(FULL * 0.9, 2.6), alt=ALT)
def binomial(c):
    draw_heap(c, H1, 0.6, 0, r"H_1")
    draw_heap(c, H2, 4.6, 0, r"H_2")
    draw_heap(c, U, 2.4, -1.75, r"H_1 \cup H_2")
