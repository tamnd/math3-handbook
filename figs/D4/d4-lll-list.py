"""D4, Chapter 5, fig:lll-list. Lists of 6 colors on K_{3,3} and the coloring that the resampling algorithm finds.

The graph is K_{3,3} with the vertices u_1, u_2, u_3 and v_1, v_2, v_3. The colors are 1, ..., 18: the pair
(u_i, v_j) owns the two colors 6(i - 1) + 2(j - 1) + 1 and + 2. The list of u_i holds the colors of its three pairs,
and so does the list of v_j. So each list has 6 colors, and each color of L(v) lies in the list of exactly one
neighbor of v: d = 1 and 2ed = 5.44 <= 6, as thm:lll-list-coloring needs. The method: with the generator
random.Random(3), each vertex takes a uniform color of its list; while an edge has the same color at its two ends,
the first such edge in the order u_1 v_1, u_1 v_2, ..., u_3 v_3 gets new colors at both ends. The program checks the
lists, that the run needs 2 resamplings and that the coloring is proper.
"""

import math
import random

from mhb.figlib import FULL, figure, style

V = [("u", i) for i in range(3)] + [("v", i) for i in range(3)]
E = [(("u", i), ("v", j)) for i in range(3) for j in range(3)]
L = {}
for i in range(3):
    L[("u", i)] = [2 * (3 * i + j) + t for j in range(3) for t in (1, 2)]
    L[("v", i)] = [2 * (3 * j + i) + t for j in range(3) for t in (1, 2)]
assert sorted(c for i in range(3) for c in L[("u", i)]) == list(range(1, 19))
for a, b in E:
    assert len(set(L[a]) & set(L[b])) == 2
for v in V:
    nbrs = [b if a == v else a for a, b in E if v in (a, b)]
    assert len(L[v]) == 6 and all(sum(1 for w in nbrs if c in L[w]) == 1 for c in L[v])
assert 2 * math.e * 1 <= 6


def run(rng):
    col = {v: rng.choice(L[v]) for v in V}
    steps = 0
    while True:
        bad = next((e for e in E if col[e[0]] == col[e[1]]), None)
        if bad is None:
            return col, steps
        for v in bad:
            col[v] = rng.choice(L[v])
        steps += 1


COL, STEPS = run(random.Random(3))
assert STEPS == 2
assert all(COL[a] != COL[b] for a, b in E)
POS = {("u", i): (0.0, 2.0 - i) for i in range(3)} | {("v", i): (3.0, 2.0 - i) for i in range(3)}

ALT = ("The complete bipartite graph with three vertices u_1, u_2, u_3 on the left and v_1, v_2, v_3 on the right. "
       "Next to each vertex is its list of six colors, numbers from 1 to 18, and the chosen color is written in "
       "bold beside the vertex. The two ends of every edge have different chosen colors.")


def show(xs):
    return r"\{" + ", ".join(str(c) for c in xs) + r"\}"


@figure("d4-lll-list", size=(FULL, 1.9), aspect="auto", alt=ALT)
def lists(c):
    for a, b in E:
        c.segment(POS[a], POS[b], color="muted", width=style.CTRL)
    for v in V:
        left = v[0] == "u"
        name = f"{v[0]}_{{{v[1] + 1}}}"
        c.point(POS[v], r=2.2)
        c.label(POS[v], name, pos="above left" if left else "above right", size="footnotesize")
        c.label((POS[v][0] + (-0.25 if left else 0.25), POS[v][1]), r"\mathbf{" + str(COL[v]) + "}",
                pos="left" if left else "right", color="accent", size="footnotesize")
        c.label((POS[v][0] + (-0.75 if left else 0.75), POS[v][1]), show(L[v]), pos="left" if left else "right",
                size="scriptsize")
