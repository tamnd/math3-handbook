"""D12, Chapter 8, fig:dyp-tree-independent. A tree with the two values at each node and a largest independent set.

The tree has 12 vertices, rooted at a. The program computes, children first, in(v) = 1 + sum of out(u) and
out(v) = sum of max(in(u), out(u)) over the children u, as in alg:dyp-tree-independent. It checks that the largest
independent set has size max(in(a), out(a)) = 7, against a search of all 4096 subsets, and recovers one set by a
walk down from the root: v is in the set when its parent is not and in(v) >= out(v). The pair in/out is written
next to each vertex, and the chosen vertices are in the accent colour.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

CHILDREN = {"a": "bcd", "b": "ef", "c": "g", "d": "hi", "e": "", "f": "jk", "g": "l", "h": "", "i": "",
            "j": "", "k": "", "l": ""}
V = list(CHILDREN)
EDGES = [(p, q) for p in V for q in CHILDREN[p]]
IN, OUT = {}, {}


def solve(v):
    IN[v], OUT[v] = 1, 0
    for u in CHILDREN[v]:
        solve(u)
        IN[v] += OUT[u]
        OUT[v] += max(IN[u], OUT[u])


solve("a")
CHOSEN = set()


def pick(v, parent_in):
    take = not parent_in and IN[v] >= OUT[v]
    if take:
        CHOSEN.add(v)
    for u in CHILDREN[v]:
        pick(u, take)


pick("a", False)
assert len(V) == 12 and len(EDGES) == 11
assert not any(p in CHOSEN and q in CHOSEN for p, q in EDGES)
best = max(k for k in range(13) for s in combinations(V, k) if not any(p in s and q in s for p, q in EDGES))
assert max(IN["a"], OUT["a"]) == len(CHOSEN) == best == 7

ALT = ("A tree with root a; a has the children b, c, d; b has e and f; c has g; d has h and i; f has j and k; g has l. "
       "Next to each vertex is the pair in/out: " + ", ".join(f"{v} {IN[v]}/{OUT[v]}" for v in V) +
       ". The vertices " + ", ".join(sorted(CHOSEN)) + " of a largest independent set are in the accent colour.")

POS = {}


def place(v, depth, nxt):
    ch = CHILDREN[v]
    if not ch:
        POS[v] = (nxt[0], -depth * 0.62)
        nxt[0] += 0.9
    else:
        for u in ch:
            place(u, depth + 1, nxt)
        POS[v] = (sum(POS[u][0] for u in ch) / len(ch), -depth * 0.62)


place("a", 0, [0.0])


@figure("d12-dyp-tree-independent", size=(FULL, 2.3), alt=ALT)
def tree(c):
    for p, q in EDGES:
        c.segment(POS[p], POS[q], color="muted", width=style.CTRL)
    for v in V:
        hot = v in CHOSEN
        c.circle(POS[v], 0.17, color="accent" if hot else "ink", width=style.CTRL,
                 fill=tint("accent", 0.55) if hot else "white")
        c.label(POS[v], v, pos="center", size="footnotesize")
        c.label((POS[v][0] + 0.2, POS[v][1]), f"{IN[v]}/{OUT[v]}", pos="right", size="scriptsize", color="muted")
