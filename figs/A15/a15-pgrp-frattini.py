"""A15, Chapter 2, fig:pgrp-frattini. The ten subgroups of D_4 with the maximal ones and the Frattini subgroup.

The program finds all subgroups of D_4 as permutations of the corners of a square, the maximal ones and their intersection."""

from itertools import combinations

from mhb.figlib import FULL, figure, tint


def elem(s, k):     # rho^k for s = 1 and rho^k sigma for s = -1
    return tuple((s * t + k) % 4 for t in range(4))


GROUP = frozenset(elem(s, k) for s in (1, -1) for k in range(4))


def close(gens):
    out, todo = {elem(1, 0)}, [elem(1, 0)]
    while todo:
        g = todo.pop()
        for h in gens:
            x = tuple(h[i] for i in g)
            if x not in out:
                out.add(x)
                todo.append(x)
    return frozenset(out)


ALL = {close(e) for r in range(3) for e in combinations(sorted(GROUP), r)}
R, S = elem(1, 1), elem(-1, 0)
R2 = elem(1, 2)
NODES = {
    "g": (GROUP, "D_4", (0, 3)),
    "a": (close([R2, S]), r"\langle \rho^2, \sigma \rangle", (-2.4, 2)),
    "b": (close([R]), r"\langle \rho \rangle", (0, 2)),
    "c": (close([R2, elem(-1, 1)]), r"\langle \rho^2, \rho\sigma \rangle", (2.4, 2)),
    "d": (close([S]), r"\langle \sigma \rangle", (-3.7, 1)),
    "e": (close([elem(-1, 2)]), r"\langle \rho^2\sigma \rangle", (-1.9, 1)),
    "f": (close([R2]), r"\langle \rho^2 \rangle", (0, 1)),
    "h": (close([elem(-1, 1)]), r"\langle \rho\sigma \rangle", (1.9, 1)),
    "i": (close([elem(-1, 3)]), r"\langle \rho^3\sigma \rangle", (3.7, 1)),
    "o": (close([]), "1", (0, 0)),
}
assert {v[0] for v in NODES.values()} == ALL and len(ALL) == 10
SUB = {k: v[0] for k, v in NODES.items()}
LINES = [(x, y) for x in SUB for y in SUB if SUB[x] < SUB[y] and not any(SUB[x] < SUB[z] < SUB[y] for z in SUB)]
MAXIMAL = [x for x, y in LINES if y == "g"]
assert sorted(MAXIMAL) == ["a", "b", "c"] and SUB["a"] & SUB["b"] & SUB["c"] == SUB["f"] and len(LINES) == 15

ALT = ("Ten boxes in four rows. At the top D4. Below it three boxes with thick frames, the subgroup of rho squared and sigma, the "
       "subgroup of rho, and the subgroup of rho squared and rho sigma. In the third row the five subgroups of order 2. The middle one, "
       "of rho squared, is filled and has lines to all three boxes above. Each of the other four has a line to one box. At the "
       "bottom the subgroup 1.")
W = {"g": 0.45, "a": 0.72, "b": 0.45, "c": 0.78, "o": 0.3}


@figure("a15-pgrp-frattini", size=(FULL, 2.7), alt=ALT)
def frattini(c):
    pos = {k: (v[2][0], 1.15 * v[2][1]) for k, v in NODES.items()}
    for x, y in LINES:
        (x0, y0), (x1, y1) = pos[x], pos[y]
        c.segment((x0, y0 + 0.24), (x1, y1 - 0.24), color="muted", width=0.7)
    for k, (x, y) in pos.items():
        w = W.get(k, 0.6)
        c.rounded_rect(x - w, y - 0.24, x + w, y + 0.24, 0.1, color="accent" if k in MAXIMAL else "ink",
                       width=1.8 if k in MAXIMAL else 0.6, fill=tint("accent", 0.6) if k == "f" else "white")
        c.label((x, y), NODES[k][1], pos="center", size="footnotesize")
