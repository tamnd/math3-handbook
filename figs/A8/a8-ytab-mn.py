"""A8, Chapter 9, fig:ytab-mn. The Murnaghan-Nakayama tree for chi^(3, 3) at the cycle type (2, 2, 2).

The program removes border strips of size 2 from (3, 3) in all ways until the diagram is empty, with the sign
(-1)^height on each edge. It checks that there are three paths, each with the product -1, so chi^(3, 3) = -3 at
(2, 2, 2). It also checks the value -3 by the Frobenius formula: the coefficient of x^(5, 4, 0) in a_delta p_2^3 in
three variables, computed by expanding polynomials.
"""

import itertools
from math import prod

from mhb.figlib import FULL, figure, tint


def partitions_inside(lam, n):
    def rec(i, left, cap):
        if i == len(lam):
            return [()] if left == 0 else []
        out = []
        for k in range(min(lam[i], cap, left), -1, -1):
            out += [(k,) + r for r in rec(i + 1, left - k, k)]
        return out
    return [tuple(x for x in nu if x) for nu in rec(0, n, lam[0])]


def skew(lam, nu):
    nu = list(nu) + [0] * (len(lam) - len(nu))
    return {(i, j) for i in range(len(lam)) for j in range(nu[i], lam[i])}


def is_strip(cells):
    start = next(iter(cells))
    seen, todo = {start}, [start]
    while todo:
        i, j = todo.pop()
        for q in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if q in cells and q not in seen:
                seen.add(q)
                todo.append(q)
    square = any({(i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)} <= cells for i, j in cells)
    return seen == cells and not square


def children(lam):
    out = []
    for nu in partitions_inside(lam, sum(lam) - 2):
        cells = skew(lam, nu)
        if is_strip(cells):
            out.append((nu, (-1) ** (len({i for i, _ in cells}) - 1)))
    return out


def paths(lam):
    if not lam:
        return [[]]
    return [[(lam, nu, s)] + p for nu, s in children(lam) for p in paths(nu)]


PATHS = paths((3, 3))
VALUES = [prod(s for _, _, s in p) for p in PATHS]
assert len(PATHS) == 3 and VALUES == [-1, -1, -1]


def frobenius():
    """Coefficient of x1^5 x2^4 in prod_{i<j}(x_i - x_j) * (x1^2 + x2^2 + x3^2)^3."""
    poly = {(0, 0, 0): 1}

    def mul(p, q):
        r = {}
        for a, u in p.items():
            for b, v in q.items():
                e = tuple(x + y for x, y in zip(a, b))
                r[e] = r.get(e, 0) + u * v
        return r
    for i, j in itertools.combinations(range(3), 2):
        ei = tuple(1 if k == i else 0 for k in range(3))
        ej = tuple(1 if k == j else 0 for k in range(3))
        poly = mul(poly, {ei: 1, ej: -1})
    p2 = {(2, 0, 0): 1, (0, 2, 0): 1, (0, 0, 2): 1}
    for _ in range(3):
        poly = mul(poly, p2)
    return poly.get((5, 4, 0), 0)


assert frobenius() == -3

# the tree: each path drawn on its own, merged where the paths share a start
NODES = {"r": ((3, 3), (0.0, 3.0)), "a": ((3, 1), (-1.6, 2.0)), "b": ((2, 2), (1.6, 2.0)),
         "a1": ((1, 1), (-1.6, 1.0)), "b1": ((2,), (0.6, 1.0)), "b2": ((1, 1), (2.6, 1.0)),
         "a2": ((), (-1.6, 0.0)), "b3": ((), (0.6, 0.0)), "b4": ((), (2.6, 0.0))}
TREE = [("r", "a"), ("r", "b"), ("a", "a1"), ("b", "b1"), ("b", "b2"), ("a1", "a2"), ("b1", "b3"), ("b2", "b4")]
SIGN = {}
for u, v in TREE:
    s = dict(children(NODES[u][0]))
    SIGN[(u, v)] = s[NODES[v][0]]
LEAVES = [("r", "a", "a1", "a2"), ("r", "b", "b1", "b3"), ("r", "b", "b2", "b4")]
assert sorted([NODES[k][0] for k in leaf] for leaf in LEAVES) == sorted([e[0] for e in p] + [()] for p in PATHS)
assert sorted([SIGN[("r", "a")] * SIGN[("a", "a1")] * SIGN[("a1", "a2")],
               SIGN[("r", "b")] * SIGN[("b", "b1")] * SIGN[("b1", "b3")],
               SIGN[("r", "b")] * SIGN[("b", "b2")] * SIGN[("b2", "b4")]]) == [-1, -1, -1]

ALT = ("A tree with the diagram 3 3 at the top. Its edges go to 3 1 with the sign plus 1 and to 2 2 with the sign "
       "minus 1. From 3 1 an edge with plus 1 goes to 1 1, and from there an edge with minus 1 goes to the empty "
       "diagram. From 2 2, an edge with plus 1 goes to 2 and an edge with minus 1 goes to 1 1; each of these then "
       "goes to the empty diagram, with plus 1 and minus 1. The three paths each have the product minus 1.")

B = 0.16


def box_size(lam):
    return (lam[0] if lam else 1) * B, max(len(lam), 1) * B


@figure("a8-ytab-mn", size=(FULL, 2.9), alt=ALT)
def mn(c):
    sc = 0.85
    for u, v in TREE:
        (lu, (x0, y0)), (lv, (x1, y1)) = NODES[u], NODES[v]
        y0, y1 = y0 * sc, y1 * sc
        h0, h1 = box_size(lu)[1], box_size(lv)[1]
        c.segment((x0, y0 - h0 / 2 - 0.06), (x1, y1 + h1 / 2 + 0.06), color="muted", width=0.6)
        s = SIGN[(u, v)]
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), "+1" if s > 0 else "-1", pos="right" if x1 == x0 else "above right" if x1 > x0 else "above left",
                size="footnotesize", color="accent")
    for lam, (x, y) in NODES.values():
        y *= sc
        w, h = box_size(lam)
        if not lam:
            c.label((x, y), r"\emptyset", pos="center", size="footnotesize")
            continue
        for i, r in enumerate(lam):
            for j in range(r):
                a, b = x - w / 2 + j * B, y + h / 2 - i * B
                c.polygon([(a, b), (a + B, b), (a + B, b - B), (a, b - B)], fill=tint("accent", 0.8), color="ink",
                          width=0.5)
    c.label((-1.6, -0.4), r"\text{path } {-1}", pos="center", size="footnotesize")
    c.label((0.6, -0.4), r"\text{path } {-1}", pos="center", size="footnotesize")
    c.label((2.6, -0.4), r"\text{path } {-1}", pos="center", size="footnotesize")
