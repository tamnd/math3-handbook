"""C7, Chapter 7, fig:tuni-tree. The nodes of branch and bound and of branch and cut for the knapsack with five things.

The program solves each relaxation in exact arithmetic: it tries all corners. It repeats both runs, with the branch x_j = 1 first
and the entry nearest to 1/2 for the branch, and with the three cover inequalities at the root for the second run."""

from fractions import Fraction as F
from itertools import product

from mhb.figlib import FULL, figure, tint

V, W = (36, 23, 29, 14, 41), (7, 4, 6, 3, 8)
COVERS = [(0, 1, 4), (1, 2, 4), (0, 1, 2)]


def solve(rows, fixed):
    """The best corner of the cube with the rows, for few rows: guess which unknowns are neither 0 nor 1."""
    best, at = None, set()
    for kind in product((0, 1, None), repeat=5):
        free = [j for j in range(5) if kind[j] is None]
        if len(free) > len(rows) or any(kind[j] not in (v, None) for j, v in fixed.items()):
            continue
        for pick in choose(len(rows), len(free)):
            m = [[F(rows[i][0][j]) for j in free] + [F(rows[i][1] - sum(rows[i][0][k] * kind[k] for k in range(5) if kind[k] is not None))]
                 for i in pick]
            s = gauss(m, len(free))
            if s is None:
                continue
            x = [F(k) if k is not None else None for k in kind]
            for j, v in zip(free, s):
                x[j] = v
            ok = all(0 <= v <= 1 for v in x) and all(x[j] == v for j, v in fixed.items())
            if ok and all(sum(a * b for a, b in zip(r, x)) <= t for r, t in rows):
                v = sum(a * b for a, b in zip(V, x))
                if best is None or v > best:
                    best, at = v, {tuple(x)}
                elif v == best:
                    at.add(tuple(x))
    return best, at


def choose(n, k):
    return [[i for i in range(n) if s >> i & 1] for s in range(1 << n) if bin(s).count("1") == k]


def gauss(m, k):
    for c in range(k):
        p = next((r for r in range(c, k) if m[r][c]), None)
        if p is None:
            return None
        m[c], m[p] = m[p], m[c]
        m[c] = [v / m[c][c] for v in m[c]]
        for r in range(k):
            if r != c:
                m[r] = [a - m[r][c] * b for a, b in zip(m[r], m[c])]
    return [m[r][k] for r in range(k)]


def run(rows):
    out, stack, best = [], [((), {})], None
    while stack:
        way, fixed = stack.pop()
        v, at = solve(rows, fixed)
        assert len(at) == 1
        x = next(iter(at))
        mid = [j for j in range(5) if x[j].denominator > 1]
        if best is not None and v // 1 <= best:
            out.append((way, v, "bound"))
        elif not mid:
            best = v
            out.append((way, v, "whole"))
        else:
            j = min(mid, key=lambda k: (abs(x[k] - F(1, 2)), k))
            out.append((way, v, "branch"))
            stack += [(way + ((j, 0),), fixed | {j: 0}), (way + ((j, 1),), fixed | {j: 1})]
    return out


PLAIN = run([(W, 15)])
CUT = run([(W, 15)] + [(tuple(int(j in C) for j in range(5)), 2) for C in COVERS])
assert [(v, k) for _, v, k in PLAIN] == [(F(159, 2), "branch"), (F(556, 7), "branch"), (77, "whole"), (F(157, 2), "branch"),
                                         (F(303, 4), "bound"), (78, "whole"), (F(235, 3), "bound")]
assert [(v, k) for _, v, k in CUT] == [(F(235, 3), "branch"), (F(389, 5), "branch"), (73, "whole"), (77, "whole"), (78, "whole")]

ALT = ("Two trees of nodes with the values of the relaxations. Left, without cuts, seven nodes: the root 79.5; for x5 = 1 the node 79.43 and for x5 = 0 "
       "the node 78.33. Below 79.43 are 77 for x1 = 1 and 78.5 for x1 = 0. Below 78.5 are 75.75 for x3 = 1 and 78 for x3 = 0. The nodes 77 and 78 are "
       "whole. Right, with three covers, five nodes: the root 78.33; for x1 = 1 the node 77.8 and for x1 = 0 the whole node 78. Below 77.8 are the whole "
       "nodes 73 for x2 = 1 and 77 for x2 = 0. The nodes 78 are the best ones and have a thick border.")


def number(v):
    s = f"{float(v):.2f}".rstrip("0").rstrip(".")
    return s


@figure("c7-tuni-tree", size=(FULL, 2.7), panels=2, ratios=(1.25, 1.0), alt=ALT, aspect="auto")
def tree(a, b):
    places = [{(): (2.6, 3), (1,): (1.4, 2), (0,): (4.0, 2), (1, 1): (0.5, 1), (1, 0): (2.4, 1), (1, 0, 1): (1.5, 0), (1, 0, 0): (3.4, 0)},
              {(): (2.4, 3), (1,): (1.4, 2), (0,): (3.6, 2), (1, 1): (0.5, 1), (1, 0): (2.4, 1)}]
    for c, nodes, at, name in ((a, PLAIN, places[0], "no cuts"), (b, CUT, places[1], "three covers")):
        c.view(-0.4, 5.0 if c is a else 4.4, -0.45, 3.75)
        for way, _, _ in nodes:
            if way:
                key = tuple(v for _, v in way)
                p, q = at[key[:-1]], at[key]
                c.segment(p, q, color="muted", width=0.8)
                j, v = way[-1]
                c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 0.04), f"x_{j + 1} = {v}", pos="left" if v else "right", size="scriptsize")
        for way, v, kind in nodes:
            x, y = at[tuple(u for _, u in way)]
            fill = tint("accent", 0.6) if kind == "whole" else "white"
            c.polygon([(x - 0.46, y - 0.19), (x + 0.46, y - 0.19), (x + 0.46, y + 0.19), (x - 0.46, y + 0.19)], fill=fill,
                      color="ink", width=1.8 if v == 78 else 0.7, **({"dash": "dashed"} if kind == "bound" else {}))
            c.label((x, y), number(v), pos="center", size="footnotesize")
        c.text((2.4, 3.5), name, pos="center", size="footnotesize", color="muted")
