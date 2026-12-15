"""D2, Chapter 1, fig:invol-catalan-family. One object of each of five Catalan families, matched by the bijections.

The Dyck path UUDUDD of semilength 3 is in the middle. The contour map sends the plane tree on the left to it, the
first return decomposition U P1 D P2 sends it to the binary tree, the root triangle sends the binary tree to the
triangulation of the pentagon, and the map that writes U^b D for each element sends the noncrossing partition below to
it. The method: the program implements the four maps as in Section 1.6, checks for n = 3 and n = 4 that each is a
bijection onto a family of C_n objects (5 and 14), and draws the images of the one path UUDUDD.
"""

from itertools import combinations
import math

from mhb.figlib import FULL, figure, style


def dyck(n):
    out = []
    for ups in combinations(range(2 * n), n):
        w = "".join("U" if i in ups else "D" for i in range(2 * n))
        h, ok = 0, True
        for s in w:
            h += 1 if s == "U" else -1
            ok = ok and h >= 0
        if ok:
            out.append(w)
    return out


def plane_tree(w):
    """The plane tree with contour w, as nested tuples of children."""
    stack = [[]]
    for s in w:
        if s == "U":
            stack.append([])
        else:
            kid = tuple(stack.pop())
            stack[-1].append(kid)
    return tuple(stack[0])


def contour(t):
    return "".join("U" + contour(k) + "D" for k in t)


def first_return(w):
    h = 0
    for i, s in enumerate(w):
        h += 1 if s == "U" else -1
        if h == 0:
            return i


def binary(w):
    """The binary tree of w = U P1 D P2, as None or (left, right)."""
    if not w:
        return None
    r = first_return(w)
    return (binary(w[1:r]), binary(w[r + 1:]))


def size(b):
    return 0 if b is None else 1 + size(b[0]) + size(b[1])


def triangles(b, vs):
    """The triangulation of the polygon with the vertices vs (in order) given by the binary tree b."""
    if b is None:
        return []
    k = size(b[0]) + 1
    return [(vs[0], vs[k], vs[-1])] + triangles(b[0], vs[:k + 1]) + triangles(b[1], vs[k:])


def nc_to_dyck(blocks, n):
    w = ""
    for i in range(1, n + 1):
        for bl in blocks:
            if min(bl) == i:
                w += "U" * len(bl)
        w += "D"
    return w


def set_partitions(s):
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def crossing(p):
    for a in p:
        for b in p:
            if a is not b:
                for x, y in combinations(sorted(a), 2):
                    for u, v in combinations(sorted(b), 2):
                        if x < u < y < v:
                            return True
    return False


for n, cn in ((3, 5), (4, 14)):
    ds = dyck(n)
    assert len(ds) == cn
    assert len({plane_tree(w) for w in ds}) == cn and all(contour(plane_tree(w)) == w for w in ds)
    assert len({binary(w) for w in ds}) == cn
    assert len({frozenset(map(frozenset, triangles(binary(w), list(range(n + 2))))) for w in ds}) == cn
    ncs = [p for p in set_partitions(list(range(1, n + 1))) if not crossing(p)]
    assert len(ncs) == cn and sorted(nc_to_dyck(p, n) for p in ncs) == sorted(ds)

W = "UUDUDD"
TREE = plane_tree(W)
BIN = binary(W)
TRI = triangles(BIN, list(range(5)))
NC = [[1, 3], [2]]
assert TREE == (((), ()),) and BIN == ((None, (None, None)), None) and nc_to_dyck(NC, 3) == W
assert sorted(map(sorted, TRI)) == [[0, 1, 3], [0, 3, 4], [1, 2, 3]]

ALT = ("Five small pictures joined by arrows. In the middle of the top row is the Dyck path UUDUDD. On its left is a "
       "plane tree: a root with one child, which has two children; the arrow is labelled contour. On its right is a "
       "binary tree: a root with a left child, which has a right child; the arrow is labelled first return. Further "
       "right is a pentagon cut into three triangles by two diagonals from vertex 3, labelled root triangle. Below "
       "the path is a circle with the points 1, 2, 3, where 1 and 3 are joined: the noncrossing partition {1,3}, {2}.")


def draw_plane(c, t, x0, y0, dx, dy):
    """Draw a plane tree with leaves at consecutive x; return the x of the root."""
    leaves = [0]

    def place(node, depth):
        if not node:
            x = x0 + leaves[0] * dx
            leaves[0] += 1
        else:
            xs = [place(k, depth + 1) for k in node]
            x = sum(xs) / len(xs)
            for k, kx in zip(node, xs):
                c.segment((x, y0 - depth * dy), (kx, y0 - (depth + 1) * dy), color="accent", width=style.CURVE)
        c.point((x, y0 - depth * dy), color="ink", r=1.8)
        return x

    return place(t, 0)


def draw_binary(c, b, x, y, dx, dy):
    c.point((x, y), color="ink", r=1.8)
    for side, kid in ((-1, b[0]), (1, b[1])):
        if kid is not None:
            q = (x + side * dx, y - dy)
            c.segment((x, y), q, color="accent", width=style.CURVE)
            draw_binary(c, kid, q[0], q[1], dx * 0.7, dy)


@figure("d2-invol-catalan-family", size=(FULL, 2.0), alt=ALT)
def family(c):
    # plane tree
    draw_plane(c, TREE, 0.05, 0.45, 0.5, 0.42)
    # Dyck path
    s, x0 = 0.15, 1.45
    pts, h = [(x0, 0)], 0
    for i, ch in enumerate(W):
        h += 1 if ch == "U" else -1
        pts.append((x0 + (i + 1) * s, h * s))
    c.segment((x0 - 0.04, 0), (x0 + 6 * s + 0.04, 0), color="muted", width=style.CTRL)
    c.polyline(pts, color="accent", width=style.CURVE)
    c.text((x0 + 3 * s, -0.16), W, pos="center", size="footnotesize")
    # binary tree
    draw_binary(c, BIN, 3.5, 0.45, 0.3, 0.42)
    # triangulation of the pentagon 0..4, with the side 0-4 at the bottom
    cx, cy, r = 4.95, 0.05, 0.42
    ang = {k: math.radians(-90 - 36 - 72 * k) for k in range(5)}
    P = {k: (cx + r * math.cos(ang[k]), cy + r * math.sin(ang[k])) for k in range(5)}
    c.polygon([P[k] for k in range(5)], color="ink", width=style.VECTOR)
    for a, b in ((0, 3), (1, 3)):
        c.segment(P[a], P[b], color="accent", width=style.CURVE)
    for k in range(5):
        c.label(P[k], str(k), pos=math.degrees(ang[k]), size="scriptsize")
    # noncrossing partition below the path
    nx, ny, nr = x0 + 3 * s, -1.12, 0.3
    Q = {i: (nx + nr * math.cos(math.radians(90 - 120 * (i - 1))), ny + nr * math.sin(math.radians(90 - 120 * (i - 1))))
         for i in range(1, 4)}
    c.circle((nx, ny), nr, color="light", width=style.CTRL)
    c.segment(Q[1], Q[3], color="accent", width=style.CURVE)
    for i in range(1, 4):
        c.point(Q[i], color="ink", r=1.8)
        c.label(Q[i], str(i), pos=90 - 120 * (i - 1), size="scriptsize")
    # arrows
    c.arrow((0.75, 0.1), (1.35, 0.1), color="muted", both=True, width=style.VECTOR)
    c.text((1.05, 0.2), "contour", pos="above", size="scriptsize")
    c.arrow((2.5, 0.1), (3.1, 0.1), color="muted", both=True, width=style.VECTOR)
    c.text((2.8, 0.2), "first return", pos="above", size="scriptsize")
    c.arrow((3.85, 0.1), (4.4, 0.1), color="muted", both=True, width=style.VECTOR)
    c.text((4.12, 0.2), "root triangle", pos="above", size="scriptsize")
    c.arrow((x0 + 3 * s, -0.28), (x0 + 3 * s, -0.6), color="muted", both=True, width=style.VECTOR)
    c.label((x0 + 3 * s + 0.05, -0.43), r"U^bD", pos="right", size="scriptsize")
